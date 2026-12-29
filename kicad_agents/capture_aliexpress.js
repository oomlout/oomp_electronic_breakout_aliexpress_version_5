// Run in Computer Use (cua_repl). Never load this script into the seller page.
async function openAliItem(url) {
    const match = /^https:\/\/www\.aliexpress\.com\/item\/(\d+)\.html(?:[?#].*)?$/.exec(url)
    if (!match) throw Error("Expected a configured AliExpress item")
    const tabs = await cua.listTabs({browser:"iab",emit:false})
    const existing = tabs.find(t => t.url?.split(/[?#]/)[0] === url.split(/[?#]/)[0])
    return existing ? cua.getTab(existing.id,{browser:"iab"}) :
        cua.createBrowserTab("iab",url,{visible:true})
}

// The embedded seller table may be visible to the browser locator even
// when the outer document's #product-description is an empty placeholder.
// Keep original DOM indices for downloadMedia, and one ordinal per photo.
async function aliSellerPanels(pw) {
    for (const selector of ["#product-description img","#nav-description img"]) {
        const panels = pw.locator(selector)
        const rows = await panels.evaluateAll(imgs=>imgs.map((i,index)=>({
            index,linked:!!i.closest('a[href*="/item/"]'),parentLink:!!i.closest("a"),
            url:(i.currentSrc||i.src||"").split(/[?#]/)[0],width:i.naturalWidth
        })))
        if (!rows.length) continue
        const fallback = selector==="#nav-description img"
        const photos = rows.filter(i=>!i.linked && !(fallback && i.parentLink))
        if (photos.some(i=>!i.url || /^(data|blob):/i.test(i.url)))
            throw Error("Scroll the expanded seller description to load every panel")
        return {selector,panels,photos}
    }
    return {photos:[]}
}

async function captureAliItem(tab, url, variant) {
    const check = async () => {
        if ((await tab.url()).split(/[?#]/)[0] !== url.split(/[?#]/)[0])
            throw Error("Item changed or redirected")
    }
    await check()
    const pw = tab.playwright
    const more = s => pw.locator(s).getByRole("button",{name:/^view more$/i})
    const initial = await pw.domSnapshot()
    if (/page you requested can not be found|page not found|slide to verify|heading "Register\/Sign in"/i.test(initial))
        throw Error("Unavailable listing or verification required. Check this item in the visible tab.")
    for (const section of ["#nav-specification","#nav-description"]) {
        if (await more(section).isVisible()) await more(section).click({position:{x:23,y:12},timeoutMs:8000})
        await more(section).waitFor({state:"hidden",timeoutMs:5000})
    }
    const snap = await pw.domSnapshot()
    if (/heading "Register\/Sign in"|slide to verify|^.*heading "Page not found"/im.test(snap))
        throw Error("Check access in the visible tab")
    const section = snap.split('heading "Description" [level=2]')[1]
    const end = section?.search(/\n- (?:heading |link "Additional regulatory|link "Product compliance|link "Sold By)/)
    if (!section || end < 0)
        throw Error("Cannot identify end of seller description")
    let description = section.slice(0,end).split("\n").map(l=>l.match(/^\s*- (?:strong|generic|paragraph|text): (.+)$/)?.[1])
        .filter(Boolean).map(s=>s.replace(/^"|"$/g,"")).filter(s=>s!=="/piece").join("\n")
    // A nested seller panel can have the same id as its empty wrapper.
    // Keep a single unambiguous rendered text block, excluding linked items.
    if (!description) {
        const blocks = await pw.locator("#product-description").evaluateAll(els=>els
            .filter(e=>e.getBoundingClientRect().height>0 && !e.querySelector('a[href*="/item/"]'))
            .map(e=>e.innerText.trim()).filter(Boolean))
        const unique = [...new Set(blocks)]
        if (unique.length === 1) description = unique[0]
    }
    const info = await pw.evaluate(()=>({
        title:[...document.querySelectorAll("h1")].map(h=>h.innerText.trim()).find(s=>s && !/^(aliexpress|ai overview)/i.test(s)),
        seller:[...document.querySelectorAll("#nav-store a[href*='/store/']")].map(a=>a.innerText.trim()).find(Boolean),
        specs:document.querySelector("#nav-specification")?.innerText.trim(),
        manual:[...document.links].find(a=>/user manual.*pdf/i.test(a.innerText))?.href.split(/[?#]/)[0],
        gallery:[...document.querySelectorAll('[class*="slider--img--"] img')].map(i=>i.currentSrc||i.src),
        options:[...document.querySelectorAll('[class*="sku--wrap"] [class*="selected"]')].map(e=>
            e.querySelector("img")?.alt || e.innerText.trim()).filter(Boolean),
        selected:[...document.querySelectorAll('[class*="sku--wrap"] [class*="selected"] img,[class*="sku--wrap"] [class*="active"] img')].map(i=>i.currentSrc||i.src)
    }))
    // Some listings have an empty storefront and identify the merchant only
    // under "Information of the Seller". Never use a recommendation's name.
    if (!info.seller && snap.includes("The seller of this item is")) {
        const names = await pw.locator('a[href*="showcredential.htm?"][href*="storeNum="]')
            .evaluateAll(links=>links.filter(a=>a.getBoundingClientRect().height>0)
                .map(a=>a.innerText.trim()).filter(Boolean))
        const sellers = [...new Set(names)]
        if (sellers.length===1 && snap.includes('The seller of this item is\n- link "'+sellers[0]+'"'))
            info.seller = sellers[0]
    }
    const {photos:rows} = await aliSellerPanels(pw)
    const photos = rows.map(i=>i.url)
    if (!info.title || !info.seller || !info.gallery.length || !info.specs || (!description && !photos.length))
        throw Error("Check the product, seller, gallery, expanded specifications and description")
    const tokens = s => " "+(s.toLowerCase().match(/\d+(?:\.\d+)?|\p{L}+/gu) || []).join(" ")+" "
    if (info.options.some(option=>!tokens(option).trim() || !tokens(variant).includes(tokens(option))))
        throw Error("Recheck selected options against YAML: "+info.options.join(", "))
    const cap = await tab.capabilities.get("pageAssets"), inv = await cap.list()
    const wanted = new Map(), missing = [], media_urls = {}
    const collect = (src, role) => {
        const name = src.split(/[?#]/)[0].split("/").pop()
        const key = name.split(/_\d+x/)[0]
        const sizes = inv.assets.filter(a=>a.kind==="image" && a.name.split(/_\d+x/)[0]===key)
        // The site can append a resize directive after its language query.
        const size = a=>Number(a.url?.split("/").pop().match(/_(\d+)x\d+/)?.[1] ||
            a.name.slice(key.length).match(/^_(\d+)x\d+/)?.[1] || (a.name===key ? Infinity : 0))
        media_urls[role] = src.split(/[?#]/)[0]
        const file = sizes.sort((a,b)=>size(b)-size(a))[0]
        if (!file) {missing.push(role);return}
        if (!wanted.has(file.id)) wanted.set(file.id,[])
        wanted.get(file.id).push(role)
    }
    for (const [group,items] of Object.entries({gallery:info.gallery,selected:info.selected,description:photos}))
        items.forEach((src,i)=>collect(src,group+"-"+String(i+1).padStart(2,"0")))
    if (info.manual) {
        const pdf = inv.assets.find(a=>a.kind==="pdf" && a.url===info.manual)
        if (pdf) wanted.set(pdf.id,["manual"])
        else missing.push("manual")
    }
    await check()
    if (!wanted.size) throw Error("No product images loaded")
    const bundle = await cap.bundle({inventoryId:inv.id,assetIds:[...wanted.keys()]})
    await check()
    const failed = new Set((bundle.failures||[]).map(a=>a.id))
    const saved = bundle.assets && new Set(bundle.assets.map(a=>a.id))
    for (const [id,roles] of wanted) {
        if (!failed.has(id) && (!saved || saved.has(id))) continue
        missing.push(...roles)
        wanted.delete(id)
    }
    const {title,seller,specs,manual,options}=info
    return JSON.stringify({url:url.split(/[?#]/)[0],title,seller,variant,options,specs,description,manual,
        manifest:bundle.manifestPath,files:Object.fromEntries(wanted),missing,media_urls})
}

// The caller must confirm a selector-free listing against the source YAML.
async function checkAliPhotoOption(tab, record) {
    if ((await tab.url()).split(/[?#]/)[0] !== record.url) throw Error("Item changed")
    const pw = tab.playwright
    const selected = await pw.evaluate(()=>[...document.querySelectorAll('[class*="sku--wrap"] [class*="selected"]')]
        .map(e=>e.querySelector("img")?.alt||e.innerText.trim()).filter(Boolean))
    const single = ["Single pictured module","Single listed module; no variant selector shown."]
    if (JSON.stringify(selected)!==JSON.stringify(record.options) ||
        (!selected.length && (!single.includes(record.variant) ||
            await pw.locator('[class*="sku--wrap"]').count()!==0)))
        throw Error("Option changed. Recheck selected option")
}

// Use only after inspecting the enlarged image. The importer requires
// the local path separately so receipt text alone cannot pick a download.
async function saveAliGalleryPhoto(tab, json, number) {
    const record = JSON.parse(json)
    const pw = tab.playwright
    const thumbs = pw.locator('[class*="slider--img--"] img')
    const role = "gallery-"+String(number).padStart(2,"0")
    const check = () => checkAliPhotoOption(tab, record)
    await check()
    if (!Number.isInteger(number) || number<1 || number>await thumbs.count()) throw Error("Invalid photo number")
    const key = await thumbs.nth(number-1).evaluate(e=>(e.currentSrc||e.src).split(/[?#]/)[0].split("/").pop().split(/_\d+x/)[0])
    if (!/^[\w.-]+$/.test(key)) throw Error("Unknown thumbnail")
    const main = pw.locator('[class*="magnifier--image"][src*="'+key+'"]')
    await main.waitFor({state:"visible",timeoutMs:5000})
    const [url,width] = await main.evaluate(e=>[e.currentSrc.split(/[?#]/)[0],e.naturalWidth])
    if (width<=220 || url.split("/").pop().split(/_\d+x/)[0]!==key) throw Error("Check the enlarged photo")
    const path = await main.downloadMedia({timeoutMs:12000})
    await check()
    if (await main.evaluate(e=>e.currentSrc.split(/[?#]/)[0])!==url) throw Error("Photo changed")
    for (const [id,roles] of Object.entries(record.files)) {
        record.files[id] = roles.filter(r=>r!==role)
        if (!record.files[id].length) delete record.files[id]
    }
    if (!record.missing.includes(role)) record.missing.push(role)
    record.media_urls = {...record.media_urls,[role]:url}
    return {receipt:JSON.stringify(record),role,path}
}

// Description ordinals exclude linked recommendations, as in captureAliItem.
// Keep the original receipt and pass the local file separately to --image.
async function saveAliDescriptionPhoto(tab, json, number) {
    const record = JSON.parse(json)
    const role = "description-"+String(number).padStart(2,"0")
    const expected = record.media_urls?.[role]
    if (!Number.isInteger(number) || number<1 || !record.missing.includes(role) ||
        !/^https:\/\/[\w.-]+\.(?:aliexpress-media|alicdn|aliexpress)\.com\//i.test(expected))
        throw Error("Choose a missing seller panel from the receipt")
    const pw = tab.playwright
    const check = async () => {
        await checkAliPhotoOption(tab, record)
        const {selector,panels,photos} = await aliSellerPanels(pw)
        const panel = photos[number-1]
        if (!panel || panel.url!==expected || !(panel.width>220))
            throw Error("Check the expanded seller panel and its resolution")
        return {selector,panels,index:panel.index}
    }
    const {selector,panels,index} = await check()
    const path = await panels.nth(index).downloadMedia({timeoutMs:12000})
    const after = await check()
    if (index!==after.index || selector!==after.selector) throw Error("Panel order changed")
    return {receipt:json,role,path}
}

// The gallery may unload full-size files when the pointer leaves a thumbnail.
// Run from the top of the product page with the same variant selected.
async function recoverAliGallery(tab, json) {
    const record = JSON.parse(json)
    const cap = await tab.capabilities.get("pageAssets")
    const pw = tab.playwright
    const check = () => checkAliPhotoOption(tab, record)
    const thumbs = pw.locator('[class*="slider--img--"] img')
    const count = await thumbs.count()
    if (!count) throw Error("Return to the same gallery first")
    for (let i=0;i<count;i++) {
        await check()
        const role = "gallery-"+String(i+1).padStart(2,"0")
        const [key,x,y] = await thumbs.nth(i).evaluate(e=>{
            const b=e.getBoundingClientRect()
            return [(e.currentSrc||e.src).split(/[?#]/)[0].split("/").pop().split(/_\d+x/)[0],
                Math.round(b.x+b.width*.42),Math.round(b.y+b.height*.46)]
        })
        if (!/^[\w.-]+$/.test(key) || x<0 || y<0) throw Error("Bring gallery into view")
        await tab.move([x,y])
        const main = pw.locator('[class*="magnifier--image"][src*="'+key+'"]')
        await main.waitFor({state:"visible",timeoutMs:6000})
        const inv = await cap.list()
        const [src,width] = await main.evaluate(e=>[e.currentSrc,e.naturalWidth])
        const asset = inv.assets.find(a=>a.url===src && a.kind==="image")
        if (!asset || width<=220) throw Error("Enlarged image unavailable for "+role)
        const result = await cap.bundle({inventoryId:inv.id,assetIds:[asset.id]})
        if (!result.assets.some(a=>a.id===asset.id)) throw Error("Export failed for "+role)
        for (const [id,roles] of Object.entries(record.files)) {
            if (!roles.includes(role)) continue
            const old = inv.assets.find(a=>a.id===id)
            if (!old || old.name.split(/_\d+x/)[0]!==key) throw Error("Gallery order changed")
            if (roles.some(r=>r.startsWith("description-")) && old.name===key) continue
            delete record.files[id]
            record.files[asset.id] = [...new Set([...(record.files[asset.id]||[]),...roles])]
        }
        if (!Object.values(record.files).some(roles=>roles.includes(role)))
            (record.files[asset.id]??=[]).push(role)
        record.missing = record.missing.filter(r=>r!==role)
        ;(record.extra_manifests??=[]).push(result.manifestPath)
    }
    await check()
    return JSON.stringify(record)
}
