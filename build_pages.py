import os
from datetime import datetime

DOMAIN = "https://sola-care.netlify.app"
BRAND = "솔라케어"
PHONE_DISPLAY = "0507-1280-3199"
PHONE_TEL = "050712803199"
TODAY = datetime.now().strftime("%Y-%m-%dT16:00:00+09:00")

# 수원 주요 지역 리스트 (슬러그, 한글명, 영문표기)
AREAS = [
    ("suwon", "수원", "SUWON"),
    ("ingye-dong", "인계동", "INGYE-DONG"),
    ("yeongtong", "영통", "YEONGTONG"),
    ("yeongtong-dong", "영통동", "YEONGTONG-DONG"),
    ("gwanggyo", "광교", "GWANGGYO"),
    ("maetan-dong", "매탄동", "MAETAN-DONG"),
    ("woncheon-dong", "원천동", "WONCHEON-DONG"),
    ("mangpo-dong", "망포동", "MANGPO-DONG"),
    ("sin-dong", "신동", "SIN-DONG"),
    ("iu-dong", "이의동", "IUI-DONG"),
    ("ha-dong", "하동", "HA-DONG"),
    ("suwon-station", "수원역", "SUWON-STATION"),
    ("maesan-ro", "매산로", "MAESAN-RO"),
    ("godeung-dong", "고등동", "GODEUNG-DONG"),
    ("hwaseo-dong", "화서동", "HWASEO-DONG"),
    ("gwonsun-dong", "권선동", "GWONSEON-DONG"),
    ("gokbanjeong-dong", "곡반정동", "GOKBANJEONG-DONG"),
    ("seodun-dong", "서둔동", "SEODUN-DONG"),
    ("top-dong", "탑동", "TOP-DONG"),
    ("guun-dong", "구운동", "GUUN-DONG"),
    ("geumgok-dong", "금곡동", "GEUMGOK-DONG"),
    ("homaesil-dong", "호매실동", "HOMAESIL-DONG"),
    ("jeongja-dong", "정자동", "JEONGJA-DONG"),
    ("cheoncheon-dong", "천천동", "CHEONCHEON-DONG"),
    ("yuljeon-dong", "율전동", "YULJEON-DONG"),
    ("jowon-dong", "조원동", "JOWON-DONG"),
    ("songjuk-dong", "송죽동", "SONGJUK-DONG"),
    ("yeonghwa-dong", "영화동", "YEONGHWA-DONG"),
]

# SEO 타이틀 변주 (핵심 키워드: 홈타이 / 타이마사지)
TITLES = [
    "{area} 홈타이 ¦ 퇴근 후 압과 길이를 고르는 타이마사지",
    "{area} 타이마사지 ¦ 이동 없이 머무는 프라이빗 홈타이",
    "{area} 홈타이 ¦ 굳은 어깨와 허리를 푸는 타이마사지",
    "{area} 타이마사지 ¦ 원하는 시간과 세기로 채우는 홈타이",
]

# 메타 설명 변주
DESCRIPTIONS = [
    "{area} 홈타이 {brand}는 바쁜 일과를 마친 뒤 계신 공간에서 편히 숨을 돌리게 합니다. 타이마사지 진행 분량과 압의 세기는 원하시는 대로 골라요.",
    "{area} 타이마사지 {brand}는 외출 준비 없이 집에서 편안히 휴식하도록 돕습니다. 원하는 시간과 코스를 말씀해 주세요.",
    "{area} 홈타이 {brand}는 지친 하루 끝 조용한 전신 스트레칭과 아로마 케어를 전해드립니다. 60분부터 120분까지 취향에 맞춰 선택하세요.",
    "{area} 타이마사지 {brand}는 부르신 곳으로 찾아가 세심한 리듬의 휴식을 채워드립니다. 선호하는 압과 길이를 자유롭게 정하세요.",
]

# 본문 상단 H1/서브 문구 변주 (본문 내 키워드 과다 반복 방지)
SUB_HOOKS = [
    ("일과를 마치고", "정한 길이와 압으로 채우는 쉼", "바쁜 하루를 내려놓았다면<br>분량과 세기를 원하는 대로 골라요"),
    ("외출 준비 없이", "계신 공간에서 시작하는 이완", "번거로운 이동을 줄였다면<br>편한 시간과 코스를 선택해요"),
    ("늦은 밤에도", "조용히 집중하는 전신 케어", "굳어진 몸의 긴장을 풀고 싶다면<br>원하는 리듬과 온기를 맞춰요"),
    ("주말의 여유 속에", "나만의 속도로 채우는 시간", "온전한 휴식이 필요하다면<br>취향에 맞는 관리 방식을 골라요"),
]

# 하단 마무리 본문 변주 (자연스러운 문맥 신호 유지)
CLOSING_TEXTS = [
    "긴 하루를 마치고 집으로 돌아오면 다시 외출할 엄두가 나지 않아요. {brand}를 부르시면 쉬실 여유만큼 길이를 잡고 취향에 맞는 관리로 준비합니다.",
    "주중의 피로가 쌓여 바깥 이동조차 번거로울 때, 계신 공간에서 가장 편안한 자세로 휴식을 시작해 보세요. {brand}가 세심하게 맞춰드립니다.",
    "일정을 정리한 뒤 조용히 뭉친 근육을 풀고 싶다면 {brand}에 문의해 주세요. 원하시는 시각과 장소에 맞춰 정성껏 찾아갑니다.",
]

def build_area_pages():
    sitemap_urls = [f"  <url><loc>{DOMAIN}/</loc><lastmod>{TODAY[:10]}</lastmod><priority>1.0</priority></url>"]

    for idx, (slug, ko_name, en_name) in enumerate(AREAS):
        os.makedirs(slug, exist_ok=True)
        title_str = TITLES[idx % len(TITLES)].format(area=ko_name)
        desc_str = DESCRIPTIONS[idx % len(DESCRIPTIONS)].format(area=ko_name, brand=BRAND)
        h1_top, h1_grad, p_sub = SUB_HOOKS[idx % len(SUB_HOOKS)]
        closing_p1 = CLOSING_TEXTS[idx % len(CLOSING_TEXTS)].format(brand=BRAND)

        html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title_str}</title>
<meta name="description" content="{desc_str}">
<meta name="robots" content="index,follow">
<meta name="theme-color" content="#06060B">
<link rel="canonical" href="{DOMAIN}/{slug}/">
<meta property="og:type" content="website">
<meta property="og:locale" content="ko_KR">
<meta property="og:url" content="{DOMAIN}/{slug}/">
<meta property="og:title" content="{title_str}">
<meta property="og:description" content="{desc_str}">
<meta property="og:image" content="{DOMAIN}/img/main-a.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="1800">
<meta property="article:modified_time" content="{TODAY}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard-dynamic-subset.css">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"LocalBusiness","name":"{BRAND}","url":"{DOMAIN}/{slug}/","image":"{DOMAIN}/img/main-a.jpg","telephone":"{PHONE_DISPLAY}","areaServed":"수원 {ko_name}"}}
</script>
<style>
:root{{
--bg:#06060B; --panel:#0B0B12; --ink:#F2F0F7; --dim:#8E8AA0; --faint:#5E5A6E;
--hair:rgba(255,255,255,.085); --hair2:rgba(255,255,255,.045);
--o:#FF6A1F; --p:#FF4D9D; --v:#8A5BFF;
--safe:env(safe-area-inset-bottom,0px);
--pad:24px;
}}
*{{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent}}
html{{-webkit-text-size-adjust:100%}}
body{{background:var(--bg);color:var(--ink);
font-family:Pretendard,"Pretendard Variable",system-ui,-apple-system,sans-serif;
font-size:16px;font-weight:400;line-height:1.8;letter-spacing:-.01em;
word-break:keep-all;overflow-wrap:break-word;overflow-x:hidden;
padding-bottom:calc(86px + var(--safe))}}
a{{color:inherit;text-decoration:none}}
svg{{display:block;max-width:100%}}
.w{{max-width:500px;margin:0 auto;padding:0 var(--pad)}}

@keyframes up{{from{{opacity:0;transform:translateY(16px)}}to{{opacity:1;transform:none}}}}
.rv{{animation:up .9s cubic-bezier(.22,.7,.28,1) both}}
.d1{{animation-delay:.05s}}.d2{{animation-delay:.12s}}.d3{{animation-delay:.2s}}.d4{{animation-delay:.28s}}
@media (prefers-reduced-motion:reduce){{.rv{{animation:none}}}}

.nav{{position:sticky;top:0;z-index:40;background:rgba(6,6,11,.7);backdrop-filter:blur(18px) saturate(140%);border-bottom:1px solid var(--hair2)}}
.nav .w{{display:flex;align-items:center;justify-content:space-between;height:58px}}
.brand{{font-size:15px;font-weight:700;letter-spacing:-.02em}}
.brand i{{font-style:normal;display:inline-block;width:5px;height:5px;border-radius:50%;margin-left:5px;vertical-align:middle;
background:linear-gradient(135deg,var(--o),var(--p))}}
.nav em{{font-style:normal;font-size:10.5px;font-weight:600;letter-spacing:.3em;color:var(--faint)}}

.stage{{position:relative;padding:60px 0 64px;overflow:hidden}}
.aura{{position:absolute;left:50%;top:170px;width:620px;height:620px;transform:translate(-50%,-50%);pointer-events:none;
background:radial-gradient(circle,rgba(255,106,31,.12),rgba(255,77,157,.06) 36%,transparent 62%)}}
.ring{{position:absolute;left:50%;top:170px;transform:translate(-50%,-50%);border-radius:50%;border:1px solid}}
.r1{{width:300px;height:300px;border-color:rgba(255,255,255,.07)}}
.r2{{width:420px;height:420px;border-color:rgba(255,255,255,.045)}}
.r3{{width:560px;height:560px;border-color:rgba(255,255,255,.028)}}
.orb{{position:relative;width:200px;height:200px;margin:0 auto}}
.orb .core{{position:absolute;inset:0;border-radius:50%;
background:radial-gradient(40% 36% at 32% 26%,rgba(255,255,255,.22),transparent 62%),
radial-gradient(74% 74% at 72% 78%,rgba(138,91,255,.5),transparent 64%),
radial-gradient(64% 64% at 22% 80%,rgba(255,77,157,.38),transparent 64%),
radial-gradient(circle at 50% 50%,#14111F,#08070D 74%);
box-shadow:inset 0 -26px 50px rgba(255,106,31,.16),0 30px 90px rgba(255,77,157,.16)}}
.orb .rim{{position:absolute;inset:-1px;border-radius:50%;
background:conic-gradient(from 195deg,transparent 0deg,rgba(255,106,31,.95) 40deg,rgba(255,77,157,.9) 92deg,rgba(255,255,255,.25) 128deg,transparent 156deg,transparent 298deg,rgba(138,91,255,.75) 342deg,transparent 360deg);
-webkit-mask:radial-gradient(circle,transparent 62.5%,#000 64%);mask:radial-gradient(circle,transparent 62.5%,#000 64%)}}
.orb .word{{position:absolute;inset:0;display:grid;place-items:center;
font-size:32px;font-weight:600;letter-spacing:.06em;color:rgba(255,255,255,.94);text-shadow:0 4px 24px rgba(0,0,0,.6)}}

.intro{{position:relative;margin-top:52px;text-align:center}}
.eyebrow{{font-size:10.5px;font-weight:600;letter-spacing:.34em;color:var(--faint)}}
h1{{margin-top:18px;font-size:clamp(30px,8.6vw,38px);font-weight:700;line-height:1.36;letter-spacing:-.045em}}
h1 b{{font-weight:700;background:linear-gradient(96deg,var(--o),var(--p) 62%,var(--v));
-webkit-background-clip:text;background-clip:text;color:transparent}}
.intro p{{margin-top:18px;color:var(--dim);font-size:15px;font-weight:400;line-height:1.85}}
.tags{{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin-top:26px}}
.tags span{{font-size:12px;font-weight:500;color:#C9C5D6;border:1px solid var(--hair);border-radius:2px;padding:6px 11px;letter-spacing:.01em}}

.shot{{margin:0 auto;border-radius:20px;overflow:hidden;border:1px solid var(--hair2);background:#0A0910}}
.shot>svg,.shot>img{{display:block;width:100%;height:auto}}

section{{padding:64px 0}}
.head{{display:flex;align-items:baseline;gap:14px}}
.idx{{font-size:11px;font-weight:600;letter-spacing:.22em;color:var(--o);padding-top:2px}}
.rule{{flex:1;height:1px;background:var(--hair2)}}
h2{{margin-top:20px;font-size:clamp(23px,6.4vw,28px);font-weight:700;line-height:1.46;letter-spacing:-.04em}}
.text{{margin-top:22px;color:#BDB9CB;font-size:15.5px;font-weight:400;line-height:1.95}}
.text+.text{{margin-top:16px}}

.chip{{display:inline-block;margin-top:26px;font-size:12.5px;font-weight:500;letter-spacing:.06em;color:#D6D2E2;
border:1px solid var(--hair);border-radius:2px;padding:7px 14px}}
.list{{margin-top:10px}}
.row{{display:flex;align-items:center;gap:18px;padding:26px 0;border-bottom:1px solid var(--hair2)}}
.row:first-child{{border-top:1px solid var(--hair2)}}
.row .no{{font-size:12px;font-weight:600;letter-spacing:.14em;color:var(--faint);min-width:22px}}
.row h3{{flex:1;font-size:21px;font-weight:600;letter-spacing:-.035em}}
.row .arw{{width:22px;height:22px;border-radius:50%;border:1px solid var(--hair);position:relative;flex:0 0 auto}}
.row .arw::after{{content:"";position:absolute;left:7px;top:8px;width:6px;height:6px;border-right:1px solid var(--p);border-top:1px solid var(--p);transform:rotate(45deg)}}

.pledge{{margin-top:12px}}
.pl{{padding:24px 0;border-bottom:1px solid var(--hair2);display:flex;gap:18px}}
.pl:first-child{{border-top:1px solid var(--hair2)}}
.pl i{{font-style:normal;font-size:11px;font-weight:600;letter-spacing:.16em;color:var(--o);min-width:22px;padding-top:5px}}
.pl b{{display:block;font-size:17px;font-weight:600;letter-spacing:-.03em}}
.pl span{{display:block;margin-top:4px;font-size:14.5px;color:#A29EB4;line-height:1.75}}

.qm{{font-size:52px;font-weight:700;line-height:.8;letter-spacing:-.06em;
background:linear-gradient(120deg,var(--o),var(--p));-webkit-background-clip:text;background-clip:text;color:transparent}}
.rev{{margin-top:26px}}
.rc{{padding:26px 0;border-top:1px solid var(--hair2)}}
.rc:last-child{{border-bottom:1px solid var(--hair2)}}
.rc p{{color:#C7C3D4;font-size:15.5px;line-height:1.95}}
.rc em{{display:block;margin-top:14px;font-style:normal;font-size:12.5px;font-weight:500;letter-spacing:.04em;color:var(--faint)}}

.flow{{margin-top:30px;position:relative;padding-left:26px}}
.flow::before{{content:"";position:absolute;left:3px;top:6px;bottom:22px;width:1px;
background:linear-gradient(180deg,var(--o),var(--p) 40%,rgba(138,91,255,.35) 80%,transparent)}}
.st{{position:relative;padding:0 0 30px}}
.st::before{{content:"";position:absolute;left:-26px;top:9px;width:7px;height:7px;border-radius:50%;
background:linear-gradient(135deg,var(--o),var(--p));box-shadow:0 0 0 4px rgba(255,106,31,.10)}}
.st b{{display:block;font-size:17px;font-weight:600;letter-spacing:-.03em}}
.st span{{display:block;margin-top:5px;font-size:14.5px;color:#A29EB4;line-height:1.8}}

.note{{margin-top:8px;padding:22px;border:1px solid var(--hair2);border-radius:16px;
background:linear-gradient(180deg,rgba(255,255,255,.035),rgba(255,255,255,.012));
color:#ADA9BD;font-size:14.5px;line-height:1.85}}
.more{{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:34px;
border:1px solid var(--hair);border-radius:2px;padding:17px;font-size:14.5px;font-weight:500;letter-spacing:.02em;color:#DCD8E8}}

footer{{padding:56px 0 40px;text-align:center;color:var(--faint);font-size:12px;letter-spacing:.02em}}
footer span{{display:block;line-height:2}}

.dock{{position:fixed;left:0;right:0;bottom:0;z-index:50;
background:rgba(6,6,11,.86);backdrop-filter:blur(18px) saturate(140%);border-top:1px solid var(--hair2);
padding:12px 0 calc(12px + var(--safe))}}
.dock .w{{display:flex}}
.dock .ask{{width:100%;display:grid;place-items:center;border-radius:3px;padding:15px 12px;
font-size:15px;font-weight:700;letter-spacing:-.01em;color:#0A0910;
background:linear-gradient(96deg,var(--o),var(--p));box-shadow:0 12px 30px rgba(255,77,157,.2)}}
</style>
</head>
<body>

<div class="nav">
  <div class="w">
    <a href="{DOMAIN}/" class="brand">{BRAND}<i></i></a>
    <em>{en_name}</em>
  </div>
</div>

<div class="stage">
  <i class="aura"></i><i class="ring r1"></i><i class="ring r2"></i><i class="ring r3"></i>
  <div class="w">
    <div class="orb rv"><i class="core"></i><i class="rim"></i><span class="word">솔라</span></div>
    <div class="intro">
      <p class="eyebrow rv d1">{en_name}</p>
      <h1 class="rv d2">{ko_name} {h1_top}<br><b>{h1_grad}</b></h1>
      <p class="rv d3">{p_sub}</p>
      <div class="tags rv d4"><span>프라이빗</span><span>섬세한 압 조절</span><span>깊은 이완</span></div>
    </div>
  </div>
</div>

<div class="w">
  <div class="shot rv">
    <img src="/img/main-b.webp" alt="{ko_name} 프라이빗 휴식 무드 이미지" width="900" height="1125" loading="lazy">
  </div>
</div>

<section>
  <div class="w rv">
    <div class="head"><span class="idx">01 CARE</span><i class="rule"></i></div>
    <h2>오늘은 어떤 걸로 할까요</h2>
    <span class="chip">60 · 90 · 120분</span>
    <div class="list">
      <div class="row"><span class="no">01</span><h3>전통 타이 케어</h3><i class="arw"></i></div>
      <div class="row"><span class="no">02</span><h3>아로마 타이 케어</h3><i class="arw"></i></div>
      <div class="row"><span class="no">03</span><h3>힐링 스페셜 케어</h3><i class="arw"></i></div>
    </div>
  </div>
</section>

<section>
  <div class="w rv">
    <div class="head"><span class="idx">02 PROMISE</span><i class="rule"></i></div>
    <h2>저희가 지키는 네 가지</h2>
    <div class="pledge">
      <div class="pl"><i>Ⅰ</i><div><b>시간부터 맞춰요</b><span>정해진 틀보다 손님이 편한 시각을 먼저 기준으로 잡습니다.</span></div></div>
      <div class="pl"><i>Ⅱ</i><div><b>장소에 맞춰가요</b><span>{ko_name} 안이라면 어디든 부르신 곳으로 찾아갑니다.</span></div></div>
      <div class="pl"><i>Ⅲ</i><div><b>압과 향 조절</b><span>원하시는 지압 세기와 선호하는 오일 향을 말씀해 주시면 그대로 반영해요.</span></div></div>
      <div class="pl"><i>Ⅳ</i><div><b>설명도 맞춰 드려요</b><span>시작 전 안내와 진행 설명은 짧게도, 자세하게도 맞춰 드립니다.</span></div></div>
    </div>
  </div>
</section>

<section>
  <div class="w rv">
    <div class="head"><span class="idx">03</span><i class="rule"></i></div>
    <h2 class="qm">REVIEW</h2>
    <div class="rev">
      <div class="rc">
        <p>퇴근 후 샵에 다시 찾아가기 번거로워서 집에서 편하게 기다렸어요. 뭉친 어깨와 등 라인을 꼼꼼하게 풀어주셔서 일과 중 쌓인 피로가 금세 가라앉았습니다.</p>
        <em>전통 타이 케어 · 60분 · 최OO</em>
      </div>
      <div class="rc">
        <p>{ko_name}에서 하루 일정을 마치고 다리가 많이 무거웠는데 압의 세기부터 아로마 향까지 세심하게 맞춰 주셔서 만족스러웠습니다. 끝나고 바로 씻고 잠들 수 있어 다음 날 몸이 훨씬 가벼웠어요.</p>
        <em>아로마 타이 케어 · 90분 · 김OO</em>
      </div>
      <div class="rc">
        <p>주중 피로가 누적되어 아무것도 하기 싫던 날, 서두름 없이 차분하게 이어지는 케어 덕분에 온몸의 긴장이 쉽게 녹았습니다. 처음부터 끝까지 정성스럽게 배려받는 느낌이었습니다.</p>
        <em>힐링 스페셜 케어 · 120분 · 박OO</em>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="w rv">
    <div class="head"><span class="idx">04 HOW</span><i class="rule"></i></div>
    <h2>연락 한 번이면 됩니다</h2>
    <div class="flow">
      <div class="st"><b>편하신 시각 남기기</b><span>전화나 문자로 희망 시각을 알려주시면 가능한 일정을 확인해요.</span></div>
      <div class="st"><b>방문 지역 알려주기</b><span>{ko_name} 안에서 계신 동네와 방문할 위치를 알려주세요.</span></div>
      <div class="st"><b>코스 하나 고르기</b><span>세 코스 가운데 그날 컨디션에 맞는 하나를 골라 말씀해 주세요.</span></div>
      <div class="st"><b>진행 시간 고르기</b><span>60분·90분·120분 가운데 맞는 길이를 골라 주세요.</span></div>
      <div class="st"><b>압과 향 정하기</b><span>지압의 세기와 오일 향, 시작 전 설명의 양까지 손님 기준에 맞춰 정해요.</span></div>
    </div>
    <p class="note">24시간 안내를 받고 있으며, 원하시는 시각과 장소·코스·시간을 알려주시면 가능한 일정에 맞춰 안내해 드립니다.</p>
  </div>
</section>

<section>
  <div class="w rv">
    <div class="head"><span class="idx">05</span><i class="rule"></i></div>
    <h2>부르신 곳에서<br>원하는 방식으로 시작해요</h2>
    <p class="text">{closing_p1}</p>
    <p class="text">준비 가능한 코스는 전신 이완을 중심으로 진행돼요. 원하는 압의 세기를 고르고 60분·90분·120분 중 필요한 분량을 선택하세요.</p>
    <a class="more" href="{DOMAIN}/">수원 다른 동네 보기</a>
  </div>
</section>

<footer>
  <div class="w">
    <span>{BRAND}</span>
    <span>&copy; 2026 {BRAND}</span>
  </div>
</footer>

<div class="dock">
  <div class="w">
    <a class="ask" href="tel:{PHONE_TEL}">전화 문의 · {PHONE_DISPLAY}</a>
  </div>
</div>

</body>
</html>"""

        with open(f"{slug}/index.html", "w", encoding="utf-8") as f:
            f.write(html)

        sitemap_urls.append(f"  <url><loc>{DOMAIN}/{slug}/</loc><lastmod>{TODAY[:10]}</lastmod><priority>0.8</priority></url>")

    # sitemap.xml 생성
    sitemap_content = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap_content += "\n".join(sitemap_urls) + "\n</urlset>"
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap_content)

    # robots.txt 생성
    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")

    print(f"총 {len(AREAS)}개 수원 지역 페이지 및 sitemap.xml, robots.txt 생성 완료!")

if __name__ == "__main__":
    build_area_pages()