"""Taş Kale Savaşı - duman testi (headless Chromium).
Kullanım:  pip install playwright && playwright install chromium
           python tests/smoke_test.py
Android cihazda yapılan gerçek testin yerine GEÇMEZ; yalnızca JavaScript hatalarını ve temel akışı yakalar."""
import sys, os, json
from playwright.sync_api import sync_playwright
HTML = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'app/src/main/assets/index.html'))
ARTIFACTS = os.path.join(os.path.dirname(__file__), 'artifacts')
os.makedirs(ARTIFACTS, exist_ok=True)
errors, results = [], []
def check(name, cond, extra=''):
    results.append((name, bool(cond), extra)); print(('OK   ' if cond else 'HATA ') + name + (' -> ' + str(extra) if extra != '' else ''))
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={'width': 960, 'height': 540}, has_touch=False)
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e) + ' | ' + str(e.stack)))
    pg.on('console', lambda m: errors.append('console.error: ' + m.text) if m.type == 'error' else None)
    pg.goto(HTML); pg.wait_for_timeout(400)
    def hs(js): pg.evaluate("menu.classList.add('hidden');" + js)
    adv = lambda n: pg.evaluate('n=>{for(let i=0;i<n;i++)update(1/60)}', n)
    check('Menü açılıyor (ilk kurulum: Başla)', pg.evaluate("mode==='menu'") and pg.inner_text('#mbtn') == 'Başla', pg.inner_text('#mbtn'))
    pg.click('#mbtn'); pg.wait_for_timeout(200)
    check('Bölüm 1 başladı', pg.evaluate("mode==='aim'&&gm==='camp'&&lvl===0"))
    check('İlk yedi bölümün zorluğu kademeli artıyor; 7. bölüm engeli azaltıldı', pg.evaluate("LV[0].hp<LV[1].hp&&LV[1].hp<LV[2].hp&&LV[2].hp<LV[3].hp&&LV[3].hp<LV[4].hp&&LV[4].hp<LV[5].hp&&LV[5].hp<LV[6].hp&&LV[0].acc<LV[1].acc&&LV[1].acc<LV[2].acc&&LV[2].acc<LV[3].acc&&LV[3].acc<LV[4].acc&&LV[4].acc<LV[5].acc&&LV[5].acc<LV[6].acc&&LV[6].pil===1&&LV[6].shots===7"))
    # --- Android geri tuşu / savaş menüsü
    back_open = pg.evaluate("handleBackButton()&&panel.classList.contains('open')&&gamePaused")
    check('Geri tuşu savaş menüsünü açıyor ve oyunu duraklatıyor', back_open)
    back_close = pg.evaluate("handleBackButton()&&!panel.classList.contains('open')&&!gamePaused")
    check('Geri tuşu açık menüyü kapatıp savaşa döndürüyor', back_close)
    pg.evaluate("openBattleMenu()")
    pg.click('[data-act=shopBattle]')
    check('Savaş menüsünden mağazaya geçince oyun duraklatılmış kalıyor', pg.evaluate("panel.classList.contains('open')&&gamePaused&&!!document.querySelector('.shopGrid')"))
    pg.click('[data-act=close]')
    check('Mağazayı kapatınca savaş devam ediyor', pg.evaluate("!panel.classList.contains('open')&&!gamePaused"))
    check('Yeni mühimmatlar ilk bölümde kilitli', pg.evaluate("left[6]===0&&left[7]===0"))
    heavy = pg.evaluate("(()=>{startAt(0);fire('P',400,-300,3);const hv=Math.hypot(pr[0].vx,pr[0].vy);pr=[];mode='aim';fire('P',400,-300,0);const sv=Math.hypot(pr[0].vx,pr[0].vy);return hv/sv})()")
    check('Ağır mühimmat menzili eskiye göre dengelendi (%94 hız)', abs(heavy-.94)<.001, heavy)
    # --- sürükle-bırak
    pg.evaluate("window.__enemyShots=0;const originalFire=fire;fire=function(owner,...args){if(owner==='E')window.__enemyShots++;return originalFire(owner,...args)}")
    hs("startAt(0);mode='aim';turnPhase='player';shotInProgress=false;shots=8;sel=0;pr=[]")
    shot_probe = pg.evaluate("(()=>{const before=shots;firePlayer({vx:380,vy:-420});return {before,after:shots,shotsUsed,mode,turnPhase,shotInProgress,projectiles:pr.slice(-1).map(p=>({ai:p.ai,owner:p.owner}))}})()")
    check('Taş mühimmatı sınırsız; atış sayacı azalmıyor', shot_probe['after'] == shot_probe['before'] && shot_probe['shotsUsed'] == 1, json.dumps(shot_probe, ensure_ascii=False))
    check('Atış oyuncu fazını kilitleyip mermiyi oluşturuyor', shot_probe['mode'] == 'flight' and shot_probe['shotInProgress'] and len(shot_probe['projectiles']) == 1, json.dumps(shot_probe, ensure_ascii=False))
    adv(1800)
    check('Rakip AI oyuncu atışından sonra yalnızca bir kez çağrıldı', pg.evaluate('window.__enemyShots===1'), pg.evaluate('window.__enemyShots'))
    check('Atış + düşman sırası sonrası tekrar nişan', pg.evaluate("mode==='aim'||mode==='lost'||mode==='won'"), pg.evaluate('mode'))
    # --- AI hedef yedeği: kale çekirdeği isabetsizse ikinci yapıyı denemeli
    hs("window.__enemyTestResult={};window.__oldSolve=solveShot;window.__oldFire=fire;try{startAt(0);ended=false;mode='aim';turnPhase='enemy';shotInProgress=false;pr=[];enemyAmmoBag=[0];lastEnemyAmmo=-1;window.__targetAttempts=[];window.__enemyFireCalls=0;const keep=cP.keep;solveShot=(tg,ax)=>{window.__targetAttempts.push(tg);return {angle:.5,speed:420,miss:tg===keep?140:50}};fire=()=>{window.__enemyFireCalls++};enemyFire();window.__enemyTestResult={attempts:window.__targetAttempts.length,backup:window.__targetAttempts[1]!==cP.keep,calls:window.__enemyFireCalls,locked:shotInProgress}}catch(e){window.__enemyTestResult={error:e.stack||String(e)}}finally{solveShot=window.__oldSolve;fire=window.__oldFire}")
    check('AI ilk hedefe ulaşamazsa yedek hedefi deniyor', pg.evaluate("!window.__enemyTestResult.error&&window.__enemyTestResult.attempts>=2&&window.__enemyTestResult.backup&&window.__enemyTestResult.calls===1&&window.__enemyTestResult.locked"), pg.evaluate("JSON.stringify(window.__enemyTestResult)"))
    # --- iptal bölgesi
    if pg.evaluate("mode==='aim'"):
        s1 = pg.evaluate('shotsUsed'); pg.mouse.move(400, 300); pg.mouse.down(); pg.mouse.move(300, 330); pg.mouse.move(300, 400); pg.mouse.up()
        check('Mancınığa bırakınca atış iptal', pg.evaluate('shotsUsed') == s1)
    # --- kayıt
    # Bayrak artık zafer koşulu değil; bütün yapıların yıkılması gerekiyor.
    pg.evaluate("""startAt(0);window.__oldEndGame=endGame;window.__victoryProbe=null;endGame=(w,m)=>window.__victoryProbe={won:w,msg:m};cE.keep.st='gone';checkCastleVictory();window.__flagOnlyVictory=window.__victoryProbe;cE.list.forEach(b=>b.st='gone');checkCastleVictory();window.__structuralVictory=window.__victoryProbe;endGame=window.__oldEndGame;cE.list.forEach(b=>b.st='solid');""")
    check('Yalnızca bayrak/çekirdek yıkılınca zafer gelmiyor', pg.evaluate("window.__flagOnlyVictory===null"))
    check('Rakip yapılarının tamamı yıkılınca zafer geliyor', pg.evaluate("window.__structuralVictory&&window.__structuralVictory.won===true"))
    hs("startAt(0)"); pg.evaluate("endGame(true,'test')")
    st = pg.evaluate("JSON.stringify({camp:SV.camp,s0:SV.stars[0],c:SV.coins,a:Object.keys(SV.ach)})")
    check('Kazanınca ilerleme/altın/başarım kaydı', pg.evaluate("SV.camp===1&&SV.stars[0]>=1&&SV.coins>0&&!!SV.ach.first"), st)
    adv(400)
    check('Kazanınca sonraki bölüm (2) başladı', pg.evaluate('lvl===1&&mode==="aim"'))
    pg.reload(); pg.wait_for_timeout(300)
    check('Yeniden açınca "Devam Et" gösteriyor', pg.inner_text('#mbtn').startswith('Devam Et — Bölüm 2'), pg.inner_text('#mbtn'))
    pg.click('#mbtn'); pg.wait_for_timeout(100)
    check('Devam Et 2. bölümden başlatıyor', pg.evaluate('lvl===1'))
    # --- kayıt şeması sürümleme, eski kayıt geçişi ve yedekten kurtarma
    pg.evaluate("""window.__savedBefore=localStorage.getItem('tks_save_v2');localStorage.setItem('tks_save_v2',JSON.stringify({camp:2,coins:321,upg:{bag:1,base:2},stars:[1,2]}));loadSave()""")
    check('Eski kayıt yeni şemaya güvenle taşınıyor', pg.evaluate("SV.schemaVersion===3&&SV.camp===2&&SV.coins===321&&SV.upg.bag===1&&SV.upg.base===2&&SV.upg.armor===0&&SV.upg.archer===0"), pg.evaluate("JSON.stringify({v:SV.schemaVersion,camp:SV.camp,coins:SV.coins,upg:SV.upg})"))
    pg.evaluate("writeSave();window.__migrated=localStorage.getItem('tks_save_v2');window.__backup=localStorage.getItem('tks_save_v2_backup');localStorage.setItem('tks_save_v2','{broken-json');loadSave()")
    check('Bozuk ana kayıt varsa yedekten ilerleme kurtarılıyor', pg.evaluate("SV.schemaVersion===3&&SV.camp===2&&SV.coins===321&&SV.upg.bag===1"), pg.evaluate("JSON.stringify({camp:SV.camp,coins:SV.coins,upg:SV.upg})"))
    pg.evaluate("localStorage.setItem('tks_save_v2',window.__migrated);localStorage.setItem('tks_save_v2_backup',window.__backup);loadSave()")
    # --- yeni mühimmat testi (4. bölüm = indeks 3: Buz, 7. bölüm: Sıçrayan)
    for L_, a in ((3, 6), (6, 7)):
        hs(f"SV.camp=11;startAt({L_})")
        check(f'Bölüm {L_+1}: mühimmat {a} açık', pg.evaluate(f'left[{a}]>0'))
        pg.evaluate(f"sel={a};firePlayer({{vx:380,vy:-420}})"); adv(900)
        check(f'Mühimmat {a} atışı hatasız', pg.evaluate('pr.length===0'))
    # --- normal shots exhausted but special ammo remains
    hs("startAt(3);shots=0;left=[999,0,0,0,0,0,1,0];sel=0;mode='aim';turnPhase='player';shotInProgress=false")
    pg.evaluate("window.__scheduled=[];const oldSchedule=schedule;schedule=(d,fn)=>window.__scheduled.push(fn);afterShot('P');schedule=oldSchedule")
    check('Normal mermi bitince özel mühimmat varsa savaş sürüyor', pg.evaluate("hasAnyAmmo()&&turnPhase==='enemy'&&window.__scheduled.length===1"), pg.evaluate("JSON.stringify({shots,left:left.slice(1),turnPhase,scheduleCount:window.__scheduled.length})"))
    hs("startAt(3);shots=0;left=[999,0,0,0,0,0,1,0];sel=6;mode='aim';turnPhase='player';shotInProgress=false;pr=[];firePlayer({vx:380,vy:-420})")
    check('Normal atış bütçesi sıfırken seçilen buz mühimmatı kullanılabiliyor', pg.evaluate("shots===0&&left[6]===0&&left[0]===999&&pr.length===1&&pr[0].ai===6"), pg.evaluate("JSON.stringify({shots,ice:left[6],projectile:pr[0]&&pr[0].ai})"))
    hs("startAt(3);shots=0;left=[999,0,0,0,0,0,0,0];sel=0;mode='aim';turnPhase='player';shotInProgress=false")
    pg.evaluate("window.__scheduled=[];const oldSchedule=schedule;schedule=(d,fn)=>window.__scheduled.push(fn);afterShot('P');schedule=oldSchedule")
    check('Sınırsız taş varken mühimmat bitti yenilgisi oluşmuyor', pg.evaluate("hasAnyAmmo()&&window.__scheduled.length===0"))
    hs("startAt(3);shots=0;left=[999,0,0,0,0,0,0,0];sel=0;mode='aim';turnPhase='player';shotInProgress=false;pr=[];firePlayer({vx:380,vy:-420})")
    check('Özel mühimmatlar da bitse taş mühimmatıyla atış yapılabiliyor', pg.evaluate("left[0]===999&&shots===0&&shotsUsed===1&&pr.length===1&&pr[0].ai===0"))
    # --- joystick
    pg.click('#settingsBtn'); pg.click('#ctrlJoy'); pg.locator('#settingsClose').evaluate('(e)=>e.click()')
    check('Joystick ayarı kaydedildi', pg.evaluate("ctrl==='joystick'&&localStorage.getItem('tks_ctrl')==='joystick'"))
    hs("startAt(1)")
    check('Tur kilidi başlangıçta oyuncuda', pg.evaluate("turnPhase==='player'&&!shotInProgress"))
    s2 = pg.evaluate('shotsUsed')
    pg.mouse.move(120, 280); pg.mouse.down(); pg.wait_for_timeout(50); pg.mouse.move(170, 230); pg.mouse.move(220, 180)
    check('Joystick parmak koyulan noktada belirdi', pg.evaluate('joy&&Math.abs(joy.sx-120)<2&&Math.abs(joy.sy-280)<2'))
    check('Joystick yönü sapan gibi ters çalışıyor', pg.evaluate('(()=>{const v=joyVec(joy);return !!v&&v.vx<0&&v.vy>0})()'), pg.evaluate('JSON.stringify(joyVec(joy))'))
    pg.screenshot(path=os.path.join(ARTIFACTS, 'shot_joystick.png'))
    pg.mouse.up()
    check('Parmak kalkınca joystick kayboldu ve ters yönde atış gerçekleşti', pg.evaluate('(expected)=>joy===null&&aimLock!==null&&aimLock.vx<0&&aimLock.vy>0&&shotsUsed===expected', s2-1), pg.evaluate('shots'))
    check('Ayrı ateş düğmesi çizilmiyor', pg.evaluate("!document.documentElement.innerHTML.includes('ATEŞ')"))
    adv(1800)
    # Joystick taban dairesi içinde bırakılırsa atış iptal edilmelidir.
    if pg.evaluate("mode==='aim'"):
        s_cancel = pg.evaluate('shotsUsed')
        pg.mouse.move(140, 260); pg.mouse.down(); pg.mouse.move(150, 255); pg.mouse.up()
        check('Joystick dairesi içinde bırakınca atış iptal', pg.evaluate('(expected)=>shotsUsed===expected&&joy===null', s_cancel))
    pg.click('#settingsBtn'); pg.click('#ctrlSling'); pg.locator('#settingsClose').evaluate('(e)=>e.click()')
    check('Sürükle moduna geri dönüş', pg.evaluate("ctrl==='slingshot'"))
    # --- modlar
    for name, fn in (('Hayatta Kalma', 'startSurvival'), ('Günlük', 'startDaily'), ('Hızlı Savaş', 'startQuick')):
        hs(fn + '()'); 
        for k in range(6):
            adv(900)
            if pg.evaluate("mode==='aim'"): pg.evaluate("sel=Math.floor(Math.random()*6);if(left[sel]<=0)sel=0;firePlayer({vx:300+Math.random()*300,vy:-(250+Math.random()*300)})")
        check(f'{name} modu 6 atış hatasız oynandı', True, pg.evaluate("gm+' '+mode+' lvl'+lvl"))
    hs("startSurvival()");
    pg.evaluate("endGame(true,'t')"); adv(400)
    check('Hayatta Kalma: kazanınca 2. dalga', pg.evaluate('wave===2&&mode==="aim"'))
    # --- günlük aynı seed
    a1 = pg.evaluate("(gm='daily',pickLevel(),CL.name+CL.wind.toFixed(4)+CL.fl.join())"); a2 = pg.evaluate("(pickLevel(),CL.name+CL.wind.toFixed(4)+CL.fl.join())")
    check('Günlük meydan okuma aynı gün aynı harita', a1 == a2, a1)
    # --- mağaza / başarım paneli
    pg.evaluate("mainMenu();SV.coins=1000;SV.upg.bag=0;writeSave()")
    pg.click('#bShop'); check('Mağaza açılıyor', pg.evaluate("panel.classList.contains('open')"))
    pg.click('[data-act=buy][data-k=bag]'); check('Mağazadan satın alma', pg.evaluate('SV.upg.bag===1&&SV.coins===850'), pg.evaluate('SV.coins'))
    # --- kendi kalemiz: zırh ve otomatik okçu savunması
    pg.evaluate("SV.coins=5000;openShop()");
    check('Mağazada kale zırhı ve okçu kulesi yükseltmeleri görünüyor', pg.locator('[data-k=armor]').count()==1 and pg.locator('[data-k=archer]').count()==1)
    pg.click('[data-act=buy][data-k=armor]')
    check('Kale zırhı satın alınıp kaydediliyor', pg.evaluate("SV.upg.armor===1&&SV.coins===4760"))
    pg.evaluate("startAt(0);const b=cP.list.find(x=>x.st==='solid');window.__armorBefore=b.hp;hurt(b,1,b.x,b.y,80);window.__armorDamage=window.__armorBefore-b.hp")
    check('Kale zırhı gelen hasarı yüzde 8 azaltıyor', pg.evaluate("Math.abs(window.__armorDamage-.92)<.001"), pg.evaluate("window.__armorDamage"))
    pg.evaluate("window.__burnBlock=cP.list.find(x=>x.st==='solid');window.__burnBlock.hp=window.__burnBlock.mhp;window.__burnBlock.burn=3;window.__burnBefore=window.__burnBlock.hp;update(.1);window.__burnDamage=window.__burnBefore-window.__burnBlock.hp")
    check('Kale zırhı yanma hasarını da yüzde 8 azaltıyor', pg.evaluate("Math.abs(window.__burnDamage-.0368)<.003"), pg.evaluate("window.__burnDamage"))
    pg.evaluate("SV.upg.archer=2;const target=cE.list.find(x=>x.st==='solid');window.__archerBefore=target.hp;turnPhase='enemy';shotInProgress=false;window.__queued=[];const oldSchedule=schedule;schedule=(d,fn)=>window.__queued.push(fn);afterShot('E');schedule=oldSchedule;window.__archerDamage=window.__archerBefore-target.hp")
    check('Okçu kulesi düşman atışından sonra otomatik karşı saldırıyor', pg.evaluate("window.__archerDamage>.53&&window.__archerDamage<.55&&turnPhase==='player'"), pg.evaluate("window.__archerDamage"))
    check('Okçu kulesi savaş alanında görünür ve ok animasyonu oluşturuyor', pg.evaluate("typeof drawArcherTower==='function'&&!!archerArrow&&archerTowerOrigin().x>0"))
    pg.reload(); pg.wait_for_timeout(250)
    check('Yeni savunma yükseltmeleri kayıt yüklemesinde korunuyor', pg.evaluate("SV.upg.armor===1&&SV.upg.archer===0"), pg.evaluate("JSON.stringify(SV.upg)"))
    pg.evaluate("openShop()")
    pg.screenshot(path=os.path.join(ARTIFACTS, 'shot_shop.png')); pg.click('[data-act=close]')
    pg.click('#bAch'); check('Başarımlar açılıyor', 'Başarımlar' in pg.inner_text('#pbox')); pg.click('[data-act=close]')
    pg.click('#bSel'); check('Bölüm seçimi açılıyor', pg.locator('#pbox .grid button').count() == pg.evaluate('LV.length')); pg.click('[data-act=close]')
    pg.screenshot(path=os.path.join(ARTIFACTS, 'shot_menu.png'))
    # --- performans modu
    pg.evaluate("saveSetting('tks_perf',false);lowPerf=false;resize()")
    pg.click('#settingsBtn'); pg.click('#perfToggle'); pg.locator('#settingsClose').evaluate('(e)=>e.click()')
    check('Düşük performans modu açılıyor ve kaydediliyor', pg.evaluate("lowPerf===true&&dpr<=1.5&&localStorage.getItem('tks_perf')==='true'"))
    # --- erişilebilirlik ve bağımsız ses seviyeleri
    pg.evaluate("musicVolumeRange.value='35';musicVolumeRange.dispatchEvent(new Event('input'));sfxVolumeRange.value='55';sfxVolumeRange.dispatchEvent(new Event('input'));largeTextToggle.click();contrastToggle.click()")
    check('Müzik ve efekt seviyeleri ayrı kaydediliyor', pg.evaluate("musicVolume===.35&&sfxVolume===.55&&localStorage.getItem('tks_music_volume')==='0.35'&&localStorage.getItem('tks_sfx_volume')==='0.55'"))
    check('Büyük yazı ve yüksek kontrast ayarları kaydediliyor', pg.evaluate("largeText&&highContrast&&document.body.classList.contains('largeText')&&document.body.classList.contains('highContrast')"))
    hs("startAt(2)"); adv(60); pg.screenshot(path=os.path.join(ARTIFACTS, 'shot_level.png'))
    # --- gerçek telefon oranına yakın dar/dikey ekran kontrolü
    pg.set_viewport_size({'width': 390, 'height': 844}); pg.wait_for_timeout(100)
    pg.evaluate("resize();mainMenu()")
    check('390x844 mobil menü görünür ve taşmadan açılıyor', pg.evaluate("innerWidth===390&&innerHeight===844&&document.querySelector('#menu').getBoundingClientRect().height>=844"))
    pg.screenshot(path=os.path.join(ARTIFACTS, 'shot_mobile_menu.png'))
    hs("startAt(2)"); pg.wait_for_timeout(100)
    check('390x844 mobil savaş sahnesi menüsüz ve geçerli', pg.evaluate("WW>0&&WH>0&&sc>0&&mode==='aim'&&document.querySelector('#menu').classList.contains('hidden')"))
    pg.screenshot(path=os.path.join(ARTIFACTS, 'shot_mobile_battle.png'))
    pg.set_viewport_size({'width': 844, 'height': 390}); pg.wait_for_timeout(100)
    hs("startAt(2)")
    check('844x390 yatay telefon savaş sahnesi doğru ölçekleniyor', pg.evaluate("innerWidth===844&&innerHeight===390&&WW>0&&WH>0&&sc>0&&mode==='aim'"))
    pg.screenshot(path=os.path.join(ARTIFACTS, 'shot_mobile_landscape_battle.png'))
    hs("startAt(2);drag={sx:PP.x,sy:PP.y,cx:PP.x-120,cy:PP.y+80};draw()")
    check('Nişan provasında yörünge ve çarpışma tahmini hesaplanıyor', pg.evaluate("!!curAim()"))
    check('Çarpışma işareti mühimmat kartlarının üstünde kalıyor', pg.evaluate("impactMarkerY(WH-20)===WH-104&&impactMarkerY(WH-150)===WH-150"))
    pg.screenshot(path=os.path.join(ARTIFACTS, 'shot_aim_prediction.png'))
    hs("startAt(2);lowPerf=false;saveSetting('tks_perf',false);const burning=cE.list.find(b=>b.st==='solid');if(burning)burning.burn=3;draw()")
    check('Yanma görseli için test kalesi hazır', pg.evaluate("cE.list.some(b=>b.st==='solid'&&b.burn>0)"))
    pg.screenshot(path=os.path.join(ARTIFACTS, 'shot_burning_castle.png'))
    # --- arka plan önbelleği ve sahne çizimi
    check('Arka plan önbelleği oluştu', pg.evaluate('!!bgA&&!!bgB'))
    check('Nişan çizgisi tahmini çarpışma işaretini çiziyor', pg.evaluate("(()=>{let n=0;const old=ctx.stroke;ctx.stroke=function(){n++;return old.call(this)};drawPath(100,GY-180,360,-260);ctx.stroke=old;return n>=2})()"))
    check('Sayfa/konsol hatası yok', not errors, errors[:5])
    b.close()
bad = [r for r in results if not r[1]]
print('\nSonuç: %d/%d test geçti' % (len(results) - len(bad), len(results)))
sys.exit(1 if bad else 0)
