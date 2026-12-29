// Run with node --test tests/capture_aliexpress.test.js. Synthetic listing only.
const test = require("node:test")
const assert = require("node:assert/strict")
const fs = require("node:fs")
const vm = require("node:vm")
const [capture,recover,savePhoto,savePanel] = vm.runInNewContext(fs.readFileSync(require.resolve("../kicad_agents/capture_aliexpress.js"),"utf8")+"\n[captureAliItem,recoverAliGallery,saveAliGalleryPhoto,saveAliDescriptionPhoto]")
const url = "https://www.aliexpress.com/item/123.html"
const src = "https://ae-pic-a1.aliexpress-media.com/kf/sample.jpg"

function listing(options=["2 Way","12V"]) {
    const snap = 'heading "Description" [level=2]\n- paragraph:\n  - text: Seller diagram\n- heading "Buyer Questions & Answers (3)" [level=2]\n- text: Ignore me'
    const locator = {
        getByRole:()=>({isVisible:async()=>false,waitFor:async()=>{}}),
        evaluateAll:fn=>fn([{currentSrc:src,naturalWidth:800,closest:()=>null}])
    }
    const cap = {
        list:()=>({id:"sample",assets:[{id:"first",name:"sample.jpg",kind:"image",url:src},
                                     {id:"advert",name:"unrelated.jpg",kind:"image",url:"other"}]}),
        bundle:({assetIds})=>{
            assert.deepEqual([...assetIds],["first"])
            return {manifestPath:"manifest.json"}
        }
    }
    return {url:async()=>url+"#nav-description",capabilities:{get:()=>cap},playwright:{
        locator:()=>locator,domSnapshot:async()=>snap,
        evaluate:async()=>({title:"example",seller:"Example",specs:"details",options,
                            gallery:[src+"_220x220.jpg"],selected:[src]})
    }}
}

test("only listing media and seller description are captured",async()=>{
    const record = JSON.parse(await capture(listing(),url,"2 Way, 12V"))
    assert.equal(record.description,"Seller diagram")
    assert.deepEqual(record.files.first,["gallery-01","selected-01","description-01"])
})
test("empty storefront needs one visible link matching the explicit seller line",async()=>{
    const tab=listing(), pw=tab.playwright
    const {evaluate,domSnapshot,locator}=pw
    const link=(innerText,height=12)=>({innerText,getBoundingClientRect:()=>({height})})
    const links=[link("Store A"),link("Store B",0)]
    pw.evaluate=async()=>({...await evaluate(),seller:undefined})
    pw.domSnapshot=async()=>await domSnapshot()+'\n- text: The seller of this item is\n- link "Store A":'
    pw.locator=s=>s.includes("showcredential")?{evaluateAll:fn=>fn(links)}:locator(s)
    const read=async()=>JSON.parse(await capture(tab,url,"2 Way, 12V"))
    assert.equal((await read()).seller,"Store A")
    links.push(link("Store B"))
    await assert.rejects(read,/seller/)
    links.shift()
    await assert.rejects(read,/seller/)
})
test("embedded seller table keeps photo order and downloads the measured panel",async()=>{
    const tab=listing(), pw=tab.playwright, original=pw.locator
    let normal=[],downloads=0
    const panel=(currentSrc,linked=false)=>({currentSrc,naturalWidth:1001,closest:()=>linked?{}:null})
    const embedded=[panel(src),panel(src+"-ad",true),panel(src+"-rear"),panel(src+"-scale?lang=en")]
    pw.locator=s=>{
        if (s==="#product-description img") return {evaluateAll:fn=>fn(normal)}
        if (s!=="#nav-description img") return original(s)
        return {evaluateAll:fn=>fn(embedded),nth:index=>({downloadMedia:async()=>{
            assert.equal(index,3)
            if (++downloads===2) normal=[...embedded]
            return "scale.jpg"
        }})}
    }
    const json=await capture(tab,url,"2 Way, 12V")
    const record=JSON.parse(json)
    assert.deepEqual(record.missing,["description-02","description-03"])
    assert.equal(record.media_urls["description-03"],src+"-scale")
    assert.equal(Object.values(record.media_urls).includes(src+"-ad"),false)
    pw.evaluate=async()=>record.options
    assert.equal((await savePanel(tab,json,3)).path,"scale.jpg")
    await assert.rejects(savePanel(tab,json,3),/order changed/)
    normal=[]
    embedded[2].currentSrc="data:image/png,placeholder"
    await assert.rejects(savePanel(tab,json,3),/load every panel/)
})
test("recover visible nested panel text only when unambiguous and outside product links",async()=>{
    const tab=listing(), locator=tab.playwright.locator
    const panel=(innerText,height=30,linked=false)=>({
        innerText,getBoundingClientRect:()=>({height}),querySelector:()=>linked?{}:null
    })
    const panels=[panel(" "),panel("Blue board\n20 mm"),panel("Blue board\n20 mm"),
        panel("Hidden variant",0),panel("Related product",30,true)]
    tab.playwright.domSnapshot=async()=>'heading "Description" [level=2]\n- img\n- heading "Questions"'
    tab.playwright.locator=s=>s==="#product-description"?{evaluateAll:fn=>fn(panels)}:locator(s)
    const read=async()=>JSON.parse(await capture(tab,url,"2 Way, 12V"))
    assert.equal((await read()).description,"Blue board\n20 mm")
    panels.push(panel("A different variant"))
    assert.equal((await read()).description,"")
})
test("query resized thumbnails cannot outrank originals",async()=>{
    const tab = listing(), cap=tab.capabilities.get(), list=cap.list
    cap.list=()=>({id:"sample",assets:[
        {id:"tiny",kind:"image",name:"sample.jpg",url:src+"?has_lang=1_220x220.jpg"},
        ...list().assets
    ]})
    const result=JSON.parse(await capture(tab,url,"2 Way, 12V"))
    assert.equal(result.media_urls["description-01"],src)
    assert.equal(result.media_urls["gallery-01"],src+"_220x220.jpg")
})
test("an omitted bundle asset keeps every shared role eligible for recovery",async()=>{
    const tab=listing()
    tab.capabilities.get().bundle=async()=>({manifestPath:"manifest.json",assets:[],failures:[]})
    const data=JSON.parse(await capture(tab,url,"2 Way, 12V"))
    assert.deepEqual(data.files,{})
    assert.deepEqual(data.missing,["gallery-01","selected-01","description-01"])
    assert.equal(data.media_urls["description-01"],src)
})
test("failed exports remain missing until explicit download import",async()=>{
    const tab=listing()
    tab.capabilities.get().bundle=async()=>({manifestPath:"manifest.json",failures:[{id:"first"}]})
    const json=await capture(tab,url,"2 Way, 12V")
    const data=JSON.parse(json)
    assert.deepEqual(data.files,{})
    assert.deepEqual(data.missing,["gallery-01","selected-01","description-01"])
    const large=src+"_960x960.jpg"
    tab.playwright.evaluate=async()=>data.options
    tab.playwright.locator=s=>s.includes("slider") ? {
        count:async()=>1,nth:()=>({evaluate:async()=>"sample.jpg"})
    } : {waitFor:async()=>{},evaluate:async fn=>fn({currentSrc:large,naturalWidth:800}),
         downloadMedia:async()=>"sample.jpg_960x960.jpg"}
    const saved=await savePhoto(tab,json,1)
    assert.equal(saved.path,"sample.jpg_960x960.jpg")
    assert.equal(JSON.parse(saved.receipt).media_urls["gallery-01"],large)
    assert.deepEqual(JSON.parse(saved.receipt).missing,data.missing)
    await assert.rejects(savePhoto(tab,json,2),/Invalid photo number/)
    tab.playwright.evaluate=async()=>["5V"]
    await assert.rejects(savePhoto(tab,json,1),/Recheck selected option/)
})
test("single pictured module requires a selector-free page before and after each download",async()=>{
    const tab=listing([])
    const data={url,variant:"Single pictured module",options:[],files:{},
        missing:["gallery-01","description-01"],media_urls:{"gallery-01":src,"description-01":src}}
    let selectors=0, downloads=0, change=false
    const image={currentSrc:src,naturalWidth:800,closest:()=>null}
    const downloadMedia=async()=>{
        downloads++
        if (change) selectors++
        return "sample.jpg"
    }
    tab.playwright.evaluate=async()=>[]
    tab.playwright.locator=s=>{
        if (s.includes("sku--wrap")) return {count:async()=>selectors}
        if (s.includes("slider")) return {count:async()=>1,nth:()=>({evaluate:fn=>fn(image)})}
        if (s==="#product-description img") return {evaluateAll:fn=>fn([image]),nth:()=>({downloadMedia})}
        return {waitFor:async()=>{},evaluate:fn=>fn(image),downloadMedia}
    }
    for (const save of [savePhoto,savePanel]) for (const variant of
        ["Single pictured module","Single listed module; no variant selector shown."]) {
        selectors=0
        change=false
        const json=JSON.stringify({...data,variant})
        assert.equal((await save(tab,json,1)).path,"sample.jpg")
        await assert.rejects(save(tab,JSON.stringify({...data,variant:"Blue"}),1),/selected option/)
        change=true
        await assert.rejects(save(tab,json,1),/selected option/)
        await assert.rejects(save(tab,json,1),/selected option/)
    }
    assert.equal(downloads,8)
})
test("direct seller panel excludes linked items and detects changes",async()=>{
    const tab=listing()
    const json=JSON.stringify({url,options:["blue"],missing:["description-01"],media_urls:{"description-01":src}})
    const image={currentSrc:src+"?language=en",naturalWidth:836,closest:()=>null}
    let downloaded=0
    tab.playwright.evaluate=async()=>["blue"]
    tab.playwright.locator=()=>({
        evaluateAll:async fn=>fn([{...image,closest:()=>({})},image]),
        nth:index=>({downloadMedia:async()=>{
            assert.equal(index,1)
            if (++downloaded===2) image.currentSrc=src+"-changed"
            return "sample.jpg"
        }})
    })
    const saved=await savePanel(tab,json,1)
    assert.equal(saved.receipt,json)
    assert.equal(saved.role,"description-01")
    assert.equal(saved.path,"sample.jpg")
    await assert.rejects(savePanel(tab,json,2),/missing seller panel/)
    image.naturalWidth=220
    await assert.rejects(savePanel(tab,json,1),/resolution/)
    image.naturalWidth=836
    await assert.rejects(savePanel(tab,json,1),/expanded seller panel/)
    tab.playwright.evaluate=async()=>["other"]
    await assert.rejects(savePanel(tab,json,1),/selected option/)
    assert.equal(downloaded,2)
})

test("wrong voltage, redirects and unavailable listings fail closed",async()=>{
    await assert.rejects(capture(listing(["2V"]),url,"2 Way, 12V"),/options/)
    await assert.rejects(capture(listing(),url.replace("123","1234"),"2 Way, 12V"),/redirected/)
    const unavailable=listing()
    unavailable.playwright.domSnapshot=async()=>"Sorry, the page you requested can not be found:("
    await assert.rejects(capture(unavailable,url,"2 Way, 12V"),/Unavailable/)
})

test("prefer the enlarged viewer and recover a gallery file while displayed",async()=>{
    const tab = listing()
    const cap = tab.capabilities.get()
    const thumb = src+"_220x220.jpg", large = src+"_960x960.jpg"
    const asset = {id:"hi",name:"sample.jpg_960x960.jpg",kind:"image",url:large}
    cap.list=async()=>({id:"observed",assets:[
        {id:"lo",name:"sample.jpg_220x220.jpg",kind:"image",url:thumb},asset
    ]})
    cap.bundle=async({assetIds})=>{
        assert.deepEqual([...assetIds],["hi"])
        return {assets:[asset],manifestPath:"gallery.json"}
    }
    const data=JSON.parse(await capture(tab,url,"2 Way, 12V"))
    assert.deepEqual(data.files.hi,["gallery-01","selected-01","description-01"])
    tab.move=async pos=>assert.deepEqual([...pos],[13,19])
    tab.playwright.evaluate=async()=>data.options
    tab.playwright.locator=s=>s.includes("slider") ? {
        count:async()=>1,nth:()=>({evaluate:async()=>["sample.jpg",13,19]})
    } : {waitFor:async()=>{},evaluate:async()=>[large,800]}
    const recovered=JSON.parse(await recover(tab,JSON.stringify({...data,files:{lo:["gallery-01"]}})))
    assert.deepEqual(recovered.files,{hi:["gallery-01"]})
    assert.deepEqual(recovered.extra_manifests,["gallery.json"])
    tab.playwright.evaluate=async()=>["2 Way","5V"]
    await assert.rejects(recover(tab,JSON.stringify(data)),/Option changed/)
})
