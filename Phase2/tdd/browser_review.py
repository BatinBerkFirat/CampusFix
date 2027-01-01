from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import io,base64,os
root=Path(__file__).resolve().parents[1]/'prototype'
out=root/'screens'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox','--disable-dev-shm-usage'])
 page=b.new_page(viewport={'width':1240,'height':940},device_scale_factor=1)
 page.on('pageerror',lambda e:print('ERROR',e))
 page.goto((root/'index.html').as_uri())
 def login(role,identifier,passcode):
  page.evaluate('(a)=>{fillDemo(...a);document.getElementById("login-form").requestSubmit()}',[role,identifier,passcode])
  page.wait_for_timeout(200)
  assert page.evaluate('currentUser.role') == role
 login('STUDENT_STAFF','202101001','demo-stu-2026')
 im=Image.new('RGB',(100,100),'red'); ex=Image.Exif();ex[270]='PRIVATE_TEST_MARKER';buf=io.BytesIO();im.save(buf,format='JPEG',exif=ex)
 page.locator('#f-photo').set_input_files({'name':'private.jpg','mimeType':'image/jpeg','buffer':buf.getvalue()})
 page.wait_for_selector('#photo-thumb img')
 cleaned=base64.b64decode(page.locator('#photo-thumb img').get_attribute('src').split(',')[1])
 assert b'PRIVATE_TEST_MARKER' not in cleaned and not Image.open(io.BytesIO(cleaned)).getexif(), 'Metadata retained'
 print('PASS: real uploaded JPEG decoded and re-encoded without EXIF metadata')
 page.evaluate('clearStagedPhoto()')
 page.evaluate('logout()')
 login('FACILITIES_STAFF','facilities@campus.edu.tr','demo-fac-2026')
 assert page.evaluate("""()=>{const i=issues.find(x=>x.status==="ASSIGNED");const before=i.tech; const sel=document.createElement("select");sel.id="sel-"+i.id;sel.append(new Option("Test","USR-TECH-02"));document.body.append(sel);assignTech(i.id);sel.remove();return i.status==="ASSIGNED" && i.tech===before}""")
 print('PASS: non-OPEN assignment is blocked even if a select is injected')
 assert page.evaluate("""()=>{const i=issues.find(x=>x.status==="OPEN");const sel=document.getElementById("sel-"+i.id);sel.value="USR-TECH-01";assignTech(i.id);return i.status==="ASSIGNED"&&i.tech==="USR-TECH-01"}""")
 print('PASS: OPEN issue can be assigned to an active technician')
 page.reload()
 login('FACILITIES_STAFF','facilities@campus.edu.tr','demo-fac-2026')
 page.set_viewport_size({'width':1240,'height':860});page.screenshot(path=str(out/'screen4_facilities_assign.png'))
 page.evaluate('logout()')
 login('ADMINISTRATOR','admin@campus.edu.tr','demo-adm-2026')
 assert page.locator('#admin-dept').is_disabled()
 assert page.evaluate('''()=>document.getElementById("admin-kpis").querySelector(".kpi-val").textContent===String(issues.filter(i=>i.department===currentUser.department).length)''')
 print('PASS: department dashboard locked to current department')
 page.set_viewport_size({'width':1240,'height':740});page.screenshot(path=str(out/'screen6_admin_reports.png'))
 b.close()
