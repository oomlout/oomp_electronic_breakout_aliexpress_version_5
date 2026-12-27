from hashlib import sha256
from html import unescape
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import yaml
from PIL import Image

from webserver.app import create_app


class BoardTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.part = "electronic_breakout_input_button_aliexpress"
        self.path = self.root/"config/part_details"/self.part/"working.yaml"
        self.path.parent.mkdir(parents=True)
        self.path.write_text("taxonomy_1: electronic\ntaxonomy_2: breakout\ntaxonomy_3: input\ntaxonomy_4: button\ntaxonomy_14: aliexpress\ncustom: keep\n")
        self.url = "/breakouts/"+self.part
        (self.root/"parts").mkdir()
        self.app = create_app(dict(TESTING=True,REPO_ROOT=self.root,
                                   CONFIG_FORM_PATH=Path(__file__).parents[1]/"config_form.yaml"))
        self.client = self.app.test_client()
        self.assertEqual(self.client.get(self.url).status_code,200)
        with self.client.session_transaction() as sess:
            self.csrf = sess['csrf_token']

    def form(self,**data):
        return dict(csrf_token=self.csrf,version=sha256(self.path.read_bytes()).hexdigest(),**data)

    def prompt(self):
        html = self.client.get(self.url).get_data(as_text=True)
        self.assertIn("Copy prompt", html)
        return unescape(html.split('aria-label="Board research prompt">')[1].split('</textarea>')[0])

    def test_research_prompt_tracks_missing_details(self):
        prompt = self.prompt()
        self.assertIn(self.part, prompt)
        self.assertIn("visible in-app browser", prompt)
        self.assertIn("pause and ask the user", prompt)
        self.assertIn("Never substitute another listing", prompt)
        self.assertIn("supplementary_reviews", prompt)
        self.assertIn("revision, mounting holes", prompt)
        self.assertNotIn("Use only that listing", prompt)
        self.assertIn("- breakout_pcb_width —", prompt)
        self.assertIn("- Top photograph", prompt)
        for forbidden in ("KiCad", "kicad_", "schematic_review", "continuity_review", "connections",
                          "Reverse-engineered", "custom: keep", "Interactive BOM", "Continuity log"):
            self.assertNotIn(forbidden, prompt)
        for key, value in [("breakout_pcb_width", "18"), ("corner_radius_mm", "0"),
                           ("mounting_holes", "[]"), ("components", "- item: Switch\n  status: footprint unknown")]:
            self.assertEqual(self.client.post(self.url, data=self.form(key=key,value=value)).status_code,302)
        prompt = self.prompt()
        self.assertIn("breakout_pcb_width: 18", prompt)
        for key in ("breakout_pcb_width", "corner_radius_mm", "mounting_holes", "components"):
            self.assertNotIn(f"- {key} —", prompt)
        self.assertIn("- Switch — footprint unknown",prompt)
        self.assertIn("- board_revision —", prompt)

    def test_no_prompt_when_only_design_and_signoff_remain(self):
        from webserver.services.board_prompt import DETAILS, EVIDENCE
        data=yaml.safe_load(self.path.read_bytes())
        data.update(dict.fromkeys(DETAILS,"recorded"))
        data.update(components=[dict(item="Switch",oomp="switch")],electronics={"voltage":5})
        self.path.write_text(yaml.safe_dump(data))
        from webserver.routes.breakouts import FILES
        for key in EVIDENCE:
            path=self.path.parent/FILES[key]
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(b"example")
        page=self.client.get(self.url).data
        self.assertIn(b"No missing reference details",page)
        self.assertNotIn(b"Copy prompt",page)

    def test_direct_listing_and_survey(self):
        url = "https://www.aliexpress.com/item/123.html"
        self.path.write_text(self.path.read_text()+f"webpage_aliexpress: {url}\n")
        pres = self.root/"parts"/self.part/"oomp_normalized/presentation"
        pres.mkdir(parents=True)
        (pres/"contact_sheet.png").write_bytes(b"one page")
        (pres/"survey.png").write_bytes(b"both pages")
        page = self.client.get(self.url).get_data(as_text=True)
        self.assertIn(f'href="{url}"', page)
        self.assertIn("Full%20survey", page)
        self.path.write_text(self.path.read_text().replace(url, "https://example.com/item/123.html"))
        self.assertNotIn(b"Open AliExpress item", self.client.get(self.url).data)

    def test_fields(self):
        payload=self.form(key="breakout_pcb_width",value="44.1")
        self.assertEqual(self.client.post(self.url,data=payload).status_code,302)
        self.assertEqual(self.client.post(self.url,data=payload).status_code,409)
        self.assertEqual(self.client.post(self.url,data=self.form(key="mounting_holes",value="[[1,2],[3,4]]")).status_code,302)
        stored=yaml.safe_load(self.path.read_bytes())
        self.assertEqual(stored["custom"],"keep")
        self.assertEqual(stored["breakout_pcb_width"],44.1)
        self.assertEqual(stored["mounting_holes"],[[1,2],[3,4]])
        self.assertEqual(self.client.post(self.url,data=self.form(key="thickness_mm",value="nan")).status_code,422)

    def test_add_breakout(self):
        r=self.client.post("/add",data=dict(family="breakout",taxonomy_3="input",taxonomy_4="switch",
                                            taxonomy_5="mini",title="Test board"),follow_redirects=True)
        self.assertEqual(r.status_code,200)
        self.assertIn(b"electronic_breakout_input_switch_mini_aliexpress",r.data)
        self.assertIn(b"Populate &amp; generate",r.data)

    def test_upload(self):
        img=BytesIO()
        Image.new("RGB",(10,10)).save(img,format="PNG")
        image=img.getvalue()
        def upload():
            return self.client.post(self.url,data=self.form(key="Top photograph",file=(BytesIO(image),"../../pic.png")))
        self.assertEqual(upload().status_code,302)
        self.assertNotIn("- Top photograph",self.prompt())
        self.assertEqual(upload().status_code,422)
        response=self.client.get(self.url+"/file/source/Top%20photograph")
        self.assertEqual(response.data,image)
        response.close()
        self.assertEqual(self.client.post(self.url,data=self.form(key="Reverse-engineered PCB",file=(BytesIO(b"bad"),"file.kicad_pcb"))).status_code,422)
        self.assertEqual(self.client.post(self.url,data=self.form(key="Reverse-engineered PCB",file=(BytesIO(b'(kicad_pcb (footprint "demo"))'),"file.kicad_pcb"))).status_code,302)
        self.assertTrue((self.path.parent/"kicad/working.kicad_pcb").exists())
        self.assertIn("evidence_files",yaml.safe_load(self.path.read_bytes()))

    def test_permissions(self):
        self.assertEqual(self.client.post(self.url,data={"key":"title"}).status_code,403)
        self.assertEqual(self.client.post(self.url,data=self.form(key="oobb_type",value="test")).status_code,400)
        self.app.config["PART_MANUAL_EDIT_ENABLED"]=False
        self.assertEqual(self.client.post(self.url,data=self.form(key="title",value="test")).status_code,403)
        self.assertEqual(self.client.post(self.url+"/generate",data=self.form()).status_code,403)

    def test_generated_and_stale(self):
        output=self.root/"parts"/self.part/"oomp_normalized"
        output.mkdir(parents=True)
        (output/"definition.sha256").write_text("old")
        self.assertIn(b"may be out of date",self.client.get(self.url).data)
        with patch("webserver.routes.breakouts.subprocess.run") as run:
            run.return_value.returncode=0
            self.assertEqual(self.client.post(self.url+"/generate",data=self.form()).status_code,302)
            self.assertEqual(run.call_args.args[0][-1], self.part)
