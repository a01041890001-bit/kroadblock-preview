#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
지역 · 작업별 전용 페이지 9개 생성기 (2026-12-11)

  실행:  python3 tools/build-region-pages.py
  결과:  jeonju/index.html  iksan/index.html  ...  tunnel/index.html

  · 메인(chadan.co.kr)과 같은 색·글꼴·버튼 톤을 쓰는 독립 페이지입니다.
  · 사진은 메인의 img/cases 를 그대로 씁니다(중복 업로드 없음).
  · ?ref= 추천인은 ref-track.js 로 그대로 따라옵니다(→ ref-track.js 의 REGION 규칙).
  · 내용을 고칠 때는 아래 REGIONS 데이터만 수정하고 다시 실행하면 됩니다.
"""

import html
import json
import os

OUT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TEL = "01041890001"
TEL_TXT = "010-4189-0001"
KAKAO = "https://pf.kakao.com/_VYTeX/chat"

# ── "무료로 먼저 쓰세요" 카드 아이콘 (2026-12-11) ─────────────────────────────
# OS 이모지(🗺️ · 📑)는 폰트에 따라 작고 뭉개져서 알아보기 어렵다는 피드백 →
# 직접 그린 SVG 아이콘(라바콘 / 서류+체크)으로 교체. 28px 에서도 형태가 살아 있게 굵기·여백을 잡았습니다.
ICO_MAP = """<svg class="i-svg" viewBox="0 0 24 24" fill="none" aria-hidden="true" focusable="false">
            <path d="M9.97 8.6Q10.9 4 12 3.6Q13.1 4 14.03 8.6Z" fill="currentColor"/>
            <path d="M9.61 9.5H14.39L15.41 12H8.59Z" fill="currentColor"/>
            <path d="M8.22 12.9H15.78L17.4 16.9H6.6Z" fill="currentColor"/>
            <rect x="5.6" y="17.5" width="12.8" height="2.9" rx="1.45" fill="currentColor"/>
          </svg>"""

ICO_DOC = """<svg class="i-svg" viewBox="0 0 24 24" fill="none" aria-hidden="true" focusable="false">
            <path d="M6.2 2.7h6.4l5.2 5.2v11.4a1.7 1.7 0 0 1-1.7 1.7H6.2a1.7 1.7 0 0 1-1.7-1.7V4.4a1.7 1.7 0 0 1 1.7-1.7Z" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/>
            <path d="M12.4 3v4.3a.7.7 0 0 0 .7.7h4.5" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/>
            <path d="M7.3 12.4l2.1 2.1 3.5-4" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M7.3 18.2h5" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/>
          </svg>"""

PRICES = [
    ("TMA1", "소형", "500,000", "600,000"),
    ("TMA2", "중형", "700,000", "800,000"),
    ("PLCS", "유도차", "800,000", "900,000"),
    ("TMA3", "고속도로 대형", "1,000,000", "1,100,000"),
    ("신호수", "1인", "200,000", "200,000"),
]

REGIONS = [
    {
        "slug": "jeonju",
        "nav": "전주",
        "eyebrow": "전북 전주 · 도로차단 · 싸인카",
        "h1": "전주 도로차단 · 싸인카<br><span class=\"hl\">24시간 배차</span>",
        "lead": "전주 시내 간선도로, 국도21·26호선, 혁신도시·덕진구·완산구 현장까지. 주소와 연락처만 남기면 필요한 대수를 저희가 산정해 바로 전화드립니다.",
        "title": "전주 도로차단 · 싸인카 대여 24시간 배차 | 전국 도로차단 서비스",
        "desc": "전주 도로차단·싸인카(사인카) 대여, TMA·PLCS·신호수 24시간 배차. 전주 시내·국도21호선·혁신도시 현장 당일 투입. 경찰서 차단 배치도·공무팀 서류 무료. 010-4189-0001.",
        "area": ["전주시 완산구", "전주시 덕진구", "혁신도시", "국도21호선", "국도26호선", "전주IC·완주"],
        "cases": [
            ("jeonju-vms-20261210.jpg", "전북 전주 · 도심 VMS", "전주 시내 VMS 도로차단 2대",
             "전주덕진경찰서 앞 간선도로. VMS 크레인 앞뒤로 싸인카 2대, 라바콘 테이퍼와 LED 화살표 유도, 경광봉 신호수로 시내 합류 차로를 통제했습니다."),
            ("jeonju-gunsan-ic-gukdo21.jpg", "전북 전주·군산 · 국도21번", "전주·군산IC 국도21번 레미콘 타설",
             "내흥암거1 레미콘 거푸집 타설 구간. 80km 제한속도에 300m·100m 공사중 표지판, 라바콘 테이퍼, X자 싸인카로 차로 하나를 확실히 막았습니다."),
            ("iksan-yongjeong-junction.jpg", "전북 익산 · 국도21호선", "익산 용정분기점 교량 차선통제",
             "같은 국도21호선 축의 교량 현장. 300m·100m 예고판과 로봇신호수, 화살표 유도판, TMA 후방 방호로 구성했습니다."),
        ],
        "intro": [
            "전주는 시내 간선도로와 국도21·26호선, 혁신도시 신설 도로가 한 생활권에 붙어 있어 <b>주간에는 시내 합류부, 야간에는 외곽 국도</b>에서 차로 통제 수요가 갈립니다. 시내 구간은 300m 전방 예고와 라바콘 테이퍼, 신호수 배치가 핵심이고, 외곽 국도는 속도가 높아 TMA 후방 방호를 먼저 세웁니다.",
            "전주덕진경찰서·전주완산경찰서 신고 건은 <b>배치도 한 장</b>이 접수 속도를 좌우합니다. 저희 무료 배치도로 도로 유형과 차단 형태만 고르면 국토교통부 「도로 공사장 교통관리지침」 기준 도면이 바로 나오고, 그대로 신고서에 붙일 수 있습니다.",
        ],
        "faq": [
            ("전주 시내는 몇 시간 안에 차량이 오나요?", "전주·익산 권역에 차량이 대기하고 있어 통상 2~3시간 안에 현장 도착이 가능합니다. 야간·주말은 배차 상황에 따라 달라지니 전화로 바로 확인해 드립니다."),
            ("시내 도로는 TMA가 꼭 필요한가요?", "제한속도 50km/h 이하 시내 구간은 싸인카와 라바콘·신호수 조합으로 충분한 경우가 많습니다. 다만 유턴·합류부처럼 뒤차가 빠르게 붙는 곳은 TMA 후방 방호를 권합니다."),
        ],
    },
    {
        "slug": "iksan",
        "nav": "익산",
        "eyebrow": "전북 익산 · 싸인카 · 도로차단",
        "h1": "익산 싸인카 · 도로차단<br><span class=\"hl\">본사 직배차</span>",
        "lead": "본사가 익산에 있습니다. 국도1·21·23·27호선, 익산IC·함열·황등 현장까지 자사 차량과 협력 5개사로 직접 배차합니다.",
        "title": "익산 싸인카 대여 · 도로차단 차량 직배차 | 전국 도로차단 서비스",
        "desc": "익산 싸인카(사인카) 대여·도로차단 차량 직배차. 국도1·21·23·27호선, 익산IC, 함열·황등 현장 당일 투입. TMA·PLCS·신호수, 경찰서 배치도·공무팀 서류 무료. 010-4189-0001.",
        "area": ["익산시 마동", "익산시 영등동", "함열읍", "황등면", "익산IC", "새만금 방조제"],
        "cases": [
            ("iksan-yongjeong-junction.jpg", "전북 익산 · 국도21호선", "익산 용정분기점 교량 차선통제",
             "국도21호선 용정분기점 교량. 300m·100m 예고판과 로봇신호수, 화살표 유도판, TMA 사인카 후방 방호로 차로를 통제했습니다."),
            ("saemangeum-its.jpg", "전북 새만금 · 익산청 ITS", "익산청 ITS · 새만금 방조제",
             "새만금 방조제 구간 1년 6개월 무사고 운영. 사전 안내 표지와 TMA 상시 배치로 통제 구간을 유지했습니다."),
            ("jeonju-gunsan-ic-gukdo21.jpg", "전북 전주·군산 · 국도21번", "전주·군산IC 국도21번 레미콘 타설",
             "익산에서 이어지는 국도21호선 축의 레미콘 타설 구간. 300m·100m 표지판과 라바콘 테이퍼, X자 싸인카로 차로를 막았습니다."),
        ],
        "intro": [
            "익산은 국도1·21·23·27호선이 교차하고 익산IC·함열·황등에 물류·건설 현장이 몰려 있어 <b>아침·저녁 시간대 통제</b>가 특히 까다롭습니다. 본사가 익산에 있어 차량·신호수를 먼저 보내고 서류를 맞추는 순서로 움직일 수 있습니다.",
            "익산국토관리청·익산경찰서 관할 현장은 서식 요구가 구체적입니다. 교통안전시설 Check List, 배치일지, 사진대지까지 <b>한 세트</b>로 맞춰 드리고, 공무팀이 별지 제1호서식에 그대로 붙일 수 있는 을지(사용내역)를 함께 만들어 드립니다.",
        ],
        "faq": [
            ("익산은 당일 배차가 되나요?", "본사가 익산 마동에 있어 국도·시내 모두 당일 배차가 가능한 경우가 많습니다. 오전 요청은 오후, 오후 요청은 야간으로 이어 붙이는 일정이 가장 원활합니다."),
            ("새만금·군산 쪽도 되나요?", "새만금 방조제와 군산·김제 방면도 같은 권역입니다. 통제 구간이 길면 TMA 2대 이상과 로봇신호수를 함께 배치합니다."),
        ],
    },
    {
        "slug": "yeosu",
        "nav": "여수",
        "eyebrow": "전남 여수 · TMA · 도로차단",
        "h1": "여수 TMA · 도로차단<br><span class=\"hl\">자동차전용도로 대응</span>",
        "lead": "여수·순천 자동차전용도로, 이순신대로·백야대교·국도17호선까지. 속도가 높은 구간은 TMA 후방 방호를 기본으로 세웁니다.",
        "title": "여수 TMA · 도로차단 차량 배차 | 자동차전용도로·교량 | 전국 도로차단 서비스",
        "desc": "여수 TMA·싸인카 도로차단 배차. 여수·순천 자동차전용도로, 백야대교, 국도17호선 현장. TMA 3대·로봇신호수·신호수 투입, 경찰서 배치도 무료. 010-4189-0001.",
        "area": ["여수시", "여수 국가산단", "백야대교", "이순신대로", "국도17호선", "순천 방면 자동차전용도로"],
        "cases": [
            ("yeosu-suncheon-tma3.jpg", "전남 여수 · 자동차전용도로", "여수·순천 자동차전용도로 TMA 3대",
             "중앙차로 분기구간 문형식 표지판 작업. 500m·300m·100m 표지판 풀세트와 싸인카 3대, 전담 신호수 2명 경광봉 유도로 차선을 규제했습니다."),
            ("yeosu-baekya-bridge.jpg", "전남 여수 · 백야대교", "여수 백야대교 편측 차단",
             "왕복 2차로 교량 편측 차단. 양단 신호수 교대 통행(교행)을 운영하고 TMA 2대로 후방을 방호했습니다."),
            ("gwangyang-namdo-bridge.jpg", "전남 광양 · 섬진강", "광양 남도대교 교량점검",
             "섬진강 아치교 교량점검차 지원. 500m·100m·60km 순차 감속과 사인카 편도 교행으로 점검 구간을 확보했습니다."),
        ],
        "intro": [
            "여수는 자동차전용도로와 국가산단 진입로가 이어져 <b>제한속도 80km/h 구간</b>이 많습니다. 이 구간은 라바콘만으로는 뒤차가 늦게 보고 들어오기 때문에 TMA를 맨 뒤에 두고 500m부터 단계적으로 속도를 떨어뜨리는 배치가 기본입니다.",
            "여수경찰서·여수경찰서 교통과와 협의하는 현장은 <b>분기점·합류부</b> 위치가 배치도의 핵심입니다. 위성 위치도에 K지점(이정)을 찍고, 선형 배치도에 표지판 거리를 넣어 한 장으로 제출할 수 있게 만들어 드립니다.",
        ],
        "faq": [
            ("여수는 TMA 몇 대가 필요한가요?", "자동차전용도로 1개 차로 통제면 TMA 1~2대, 전면통제나 분기점 작업이면 3대까지 봅니다. 통제 구간 길이와 진입 램프 수에 따라 달라져 현장 주소만 주시면 산정해 드립니다."),
            ("야간 작업도 하나요?", "여수·광양 야간 작업은 많습니다. 야간에는 벌룬 조명 1~2기를 기본으로 지원하고, 야간 단가가 적용됩니다."),
        ],
    },
    {
        "slug": "suncheon",
        "nav": "순천",
        "eyebrow": "전남 순천 · 도로차단 · 싸인카",
        "h1": "순천 도로차단 · 싸인카<br><span class=\"hl\">국도·시내 동시 대응</span>",
        "lead": "순천 시내 간선도로, 순천IC·서면·별량, 국도2·17·22호선 현장까지. 시내는 신호수, 외곽은 TMA로 나눠 배치합니다.",
        "title": "순천 도로차단 · 싸인카 대여 배차 | 국도2·17·22호선 | 전국 도로차단 서비스",
        "desc": "순천 도로차단·싸인카 대여, TMA·PLCS·신호수 배차. 순천 시내·순천IC·별량·서면, 국도2·17·22호선 현장 대응. 배치도·공무팀 서류 무료. 010-4189-0001.",
        "area": ["순천시", "순천IC", "별량면", "서면", "국도2호선", "국도17호선"],
        "cases": [
            ("yeosu-suncheon-tma3.jpg", "전남 여수·순천 · 자동차전용도로", "여수·순천 자동차전용도로 TMA 3대",
             "순천 방면 자동차전용도로 분기구간. 문형식 표지판 작업에 싸인카 3대와 전담 신호수 2명을 투입했습니다."),
            ("gwangyang-namdo-bridge.jpg", "전남 광양 · 섬진강", "광양 남도대교 교량점검",
             "순천에서 가까운 섬진강 교량 점검 현장. 순차 감속 표지와 사인카 편도 교행으로 작업 공간을 확보했습니다."),
            ("damyang-daegok-tunnel.jpg", "전남 담양 · 국도24호선", "담양 대곡터널 굴삭기 작업",
             "터널 진입 전 구간 굴삭기 작업. 500m부터 해제까지 단계별 표지판과 TMA 2대, 로봇신호수로 차선을 규제했습니다."),
        ],
        "intro": [
            "순천은 시내 간선도로와 국도2·17·22호선이 겹쳐 <b>한 현장 안에서도 시내 구간과 외곽 구간의 통제 방식이 다릅니다</b>. 시내는 짧은 예고 거리와 신호수 위주, 외곽은 500m 예고와 TMA 후방 방호로 나눠 세우면 경찰 협의도 수월합니다.",
            "순천경찰서·순천시청 도로관리 부서가 함께 보는 현장은 도로점용허가와 도로공사 신고가 <b>두 절차</b>로 나뉩니다. 어느 쪽이 먼저인지 미리 확인해 드리고, 필요한 서류를 그 순서대로 준비합니다.",
        ],
        "faq": [
            ("순천 시내 소규모 작업도 부르나요?", "TMA1 1대와 신호수 2명 정도의 소규모 현장도 갑니다. 3일 기준 270만 원 선에서 안내드리고, 현장 여건에 따라 조정합니다."),
            ("순천IC 고속도로 진입부는 어떻게 하나요?", "고속도로 본선·램프는 한국도로공사 협의가 먼저입니다. 공사중·갓길없음 예고판과 TMA 배치로 갓길 차단을 구성합니다."),
        ],
    },
    {
        "slug": "mokpo",
        "nav": "목포·해남",
        "eyebrow": "전남 목포 · 해남 · 도로차단",
        "h1": "목포·해남 도로차단<br><span class=\"hl\">교량·국도 배차</span>",
        "lead": "목포대교·해남 국도13호선, 영암·무안·진도 방면까지. 해상 교량과 왕복 2차로 국도는 교행 운영까지 함께 봅니다.",
        "title": "목포·해남 도로차단 · 싸인카 배차 | 목포대교·국도13호선 | 전국 도로차단 서비스",
        "desc": "목포·해남 도로차단 배차. 목포대교 해상교량, 해남 국도13호선, 영암·무안·진도 방면 현장. TMA·로봇신호수·교행 운영, 배치도 무료. 010-4189-0001.",
        "area": ["목포시", "목포대교", "해남군", "국도13호선", "영암군", "무안군", "진도"],
        "cases": [
            ("mokpo-bridge.jpg", "전남 목포 · 해상교량", "목포대교 해상 사장교 차선통제",
             "목포대교 주탑 구간. 500m·300m·100m 순차 예고와 로봇신호수, 사인카, 해제 표지까지 표준 배치로 구성했습니다."),
            ("haenam-gukdo13.jpg", "전남 해남 · 국도13호선", "해남 국도13호선 완도방면",
             "1km부터 해제까지 7단계 안전표지판과 TMA 2대, 로봇신호수·전담 신호수를 투입한 국도 차선규제입니다."),
            ("naju-gomak-bridge.jpg", "전남 나주 · 국도1호선", "나주 고막교 신축이음 보수",
             "국도1호선 고막교 신축이음 보수. 500m·300m·100m 순차 예고와 TMA 거치로 교량 작업 구간을 확보했습니다."),
        ],
        "intro": [
            "목포·해남은 <b>해상 교량과 왕복 2차로 국도</b>가 중심이라 차로를 하나만 막아도 교행 운영이 필요합니다. 양단에 신호수를 세우고 교대 통행을 돌리는 방식이 가장 안전하고, 교량 주탑·신축이음 구간은 TMA를 뒤에 붙여 방호합니다.",
            "해남·영암·진도로 이어지는 국도13호선은 1km 전방부터 단계별 예고판이 필요합니다. 500m·300m·100m·50m와 해제 표지까지 <b>7단계</b>를 기본으로 세팅합니다.",
        ],
        "faq": [
            ("목포대교 같은 해상교량도 작업하나요?", "네. 주탑 구간 통제와 교량 점검차 지원 모두 진행했습니다. 해상 구간은 바람이 강해 표지판 고정과 야간 조명을 추가로 확인합니다."),
            ("진도·완도 방면도 가나요?", "해남·진도·완도 방면 국도는 같은 권역으로 배차합니다. 다만 이동 시간이 길어 당일 오전 요청은 오후 착수로 안내드립니다."),
        ],
    },
    {
        "slug": "seoul",
        "nav": "서울·수도권",
        "eyebrow": "서울 · 경기 · 인천 · 도로차단",
        "h1": "서울·수도권 도로차단<br><span class=\"hl\">도심·지하차도 배차</span>",
        "lead": "서울 도심 간선도로, 지하차도·고가차도, 경기·인천 외곽 국도까지. 야간 2차로·전면통제처럼 시간이 짧은 작업에 강합니다.",
        "title": "서울·수도권 도로차단 · 싸인카 배차 | 도심·지하차도 | 전국 도로차단 서비스",
        "desc": "서울·경기·인천 도로차단·싸인카 배차. 도심 간선도로, 지하차도·고가차도, 야간 2차로·전면통제. TMA·신호수, 경찰서 배치도·공무팀 서류 무료. 010-4189-0001.",
        "area": ["서울 송파·위례", "서울 도심 간선도로", "경기 과천·성남", "경기 화성", "인천", "수도권 고속도로"],
        "cases": [
            ("songpa-wiryae-underpass.jpg", "서울 송파 · 위례", "송파·위례 지하차도",
             "지하차도 진입부 통제 구간. 투입 인력 안전교육 후 신호수를 배치하고 차량 동선을 분리했습니다."),
            ("gwacheon-underpass-night.jpg", "경기 과천 · 야간", "과천대로 지하차도 야간 2차로",
             "양재·사당 방면 지하차도 진입부 2차로 차단. LED 전광판과 TMA, 야간 LED 경광콘·화살표 유도판으로 통제했습니다."),
            ("hwaseong-gukdo39-82.jpg", "경기 화성 · 국도39·82", "화성 국도 39 · 82호선",
             "갓길 차단과 TMA 후방 보호, 로봇신호수 배치로 주행 차로 안전을 확보한 현장입니다."),
        ],
        "intro": [
            "서울·수도권은 <b>허가 시간이 짧고 교통량이 많은</b> 것이 특징입니다. 22시부터 05시 사이에 끝내야 하는 작업은 진입·철수 시간까지 계산해 차량 대수와 신호수 위치를 미리 정해 두는 것이 핵심입니다.",
            "도심 지하차도·고가차도는 진입부 사전 예고가 특히 중요합니다. 지하차도 입구 300m 전부터 LED 전광판과 화살표 유도판을 세우고, 본선에는 TMA를 맨 뒤에 배치합니다. 서울경찰서·경기남부경찰청 신고 서류도 같은 기준으로 맞춰 드립니다.",
        ],
        "faq": [
            ("서울 야간 작업도 배차되나요?", "서울·경기 권역 야간 배차는 가능합니다. 다만 도심은 진입 시간이 정해져 있어 22시 이후 착수를 기본으로 안내드립니다."),
            ("수도권은 단가가 다른가요?", "단가는 전국 동일 기준(1대·1일)이고, 이동 거리에 따라 출동비가 붙는 경우가 있습니다. 현장 주소를 주시면 총액으로 안내드립니다."),
        ],
    },
    {
        "slug": "daejeon",
        "nav": "대전·충청",
        "eyebrow": "대전 · 세종 · 충청 · 도로차단",
        "h1": "대전·세종·충청 도로차단<br><span class=\"hl\">고속도로 갓길 대응</span>",
        "lead": "경부·서해안고속도로 갓길 작업, 대전 도심·세종 신도시, 충남·충북 국도까지. 갓길 차단과 터널 작업을 자주 합니다.",
        "title": "대전·세종·충청 도로차단 · 싸인카 배차 | 고속도로 갓길 | 전국 도로차단 서비스",
        "desc": "대전·세종·충청 도로차단·싸인카 배차. 경부·서해안고속도로 갓길 작업, 대전 도심·세종, 충남·충북 국도·터널. TMA·신호수, 배치도 무료. 010-4189-0001.",
        "area": ["대전시", "세종시", "충남 대천·보령", "서해안고속도로", "경부고속도로", "충북 청주"],
        "cases": [
            ("daecheon-ic-shoulder.jpg", "충남 대천 · 서해안고속도로", "서해안고속도로 대천IC 갓길",
             "대천톨게이트 195.4k 갓길 차단. 공사중 500m·갓길없음 300m 예고판과 TMA, 해제 표지로 마무리했습니다."),
            ("buan-deokrim2-bridge.jpg", "전북 부안 · 서해안고속도로", "부안 덕림2교 방호벽 보수",
             "같은 서해안고속도로 축의 교량 방호벽 보수. 갓길 차단과 TMA, 로봇신호수를 배치했습니다."),
            ("changwon-pallyong-tunnel.jpg", "경남 창원 · 팔룡터널", "창원 팔룡터널 고소작업차 점검",
             "민자터널 진입부·내부 고소작업차 점검. 사인카 2대와 TMA로 3중 방호를 구성했습니다."),
        ],
        "intro": [
            "대전·세종·충청은 <b>고속도로 갓길 작업 비중이 높습니다</b>. 갓길은 차로보다 폭이 좁아 TMA를 갓길 안쪽에 붙이고, 500m 전방에 공사중·갓길없음 예고판을 세우는 순서가 중요합니다.",
            "터널·교량 작업은 진입 전부터 속도를 떨어뜨려야 합니다. 터널 입구 300m 전 예고, 내부 조명과 점멸등, 출구 해제 표지까지 한 세트로 준비하고, 공무팀 서류에 들어갈 <b>차량번호·이정·인원</b>을 현장에서 바로 기록해 드립니다.",
        ],
        "faq": [
            ("고속도로 갓길 작업도 되나요?", "네. 다만 고속도로 본선·갓길은 한국도로공사 협의가 먼저입니다. 협의에 필요한 교통관리계획과 배치도를 함께 준비해 드립니다."),
            ("세종·청주도 배차되나요?", "대전 권역에서 세종·청주·천안까지 함께 봅니다. 이동 시간을 감안해 오전 요청은 오후 착수로 안내드리는 경우가 있습니다."),
        ],
    },
    {
        "slug": "busan",
        "nav": "부산·경남",
        "eyebrow": "부산 · 경남 · 도로차단",
        "h1": "부산·경남 도로차단<br><span class=\"hl\">교량·야간전면통제</span>",
        "lead": "부산 을숙도대교·남항대교, 창원·김해 산단 도로, 경남 국도까지. 야간 전면통제와 교량 작업 경험이 많습니다.",
        "title": "부산·경남 도로차단 · 싸인카 배차 | 교량·야간전면통제 | 전국 도로차단 서비스",
        "desc": "부산·경남 도로차단·싸인카 배차. 을숙도대교·남항대교 야간 전면통제, 창원·김해 산단, 경남 국도. TMA·신호수, 경찰서 배치도 무료. 010-4189-0001.",
        "area": ["부산시", "을숙도대교", "창원시", "김해시", "경남 산단", "남해고속도로"],
        "cases": [
            ("busan-eulsukdo-night.jpg", "부산 · 야간전면통제", "부산 을숙도대교 야간 전면통제",
             "천마터널·녹산산단 방면 대형 행사. 경찰 순찰차와 공조해 TMA X자 사인보드와 라바콘 테이퍼로 전면 통제했습니다."),
            ("changwon-pallyong-tunnel.jpg", "경남 창원 · 팔룡터널", "창원 팔룡터널 고소작업차 점검",
             "민자터널 진입부와 내부 고소작업차 점검. 사인카 2대와 AEROSOFT TMA로 3중 방호를 세웠습니다."),
            ("seongju-tunnel-wallwash-20261210.jpg", "경북 성주 · 터널 벽면세척", "성주터널 벽면세척 500m 표지판·싸인카",
             "터널 벽면 물청소 구간 주간 차선규제. 500m·300m·100m·50m 표지판과 X자 LED 싸인카, 입구 전담 신호수를 배치했습니다."),
        ],
        "intro": [
            "부산은 <b>교량과 터널이 이어지는 구간</b>이 많아 전면통제와 편측 차단이 자주 필요합니다. 을숙도대교처럼 야간에 행사·점검으로 길을 완전히 막는 경우는 경찰 순찰차와 공조해 진입 차단 → 내부 정리 → 해제 순서로 움직입니다.",
            "창원·김해 산단은 대형 차량 통행이 많아 TMA 후방 방호를 기본으로 세우고, 요금소·진입로 전방에 해제 표지를 반드시 넣습니다. 부산경찰청·경남경찰청 신고 서류도 같은 기준으로 맞춰 드립니다.",
        ],
        "faq": [
            ("야간 전면통제도 가능한가요?", "가능합니다. 전면통제는 진입 차단 차량과 내부 유도 인력이 함께 필요해 TMA 2대 이상과 신호수 4명 이상을 기본으로 잡습니다."),
            ("부산에서 경남 산단까지 가나요?", "부산·창원·김해·양산은 한 권역으로 배차합니다. 산단 내부 도로는 관할 협의가 필요해 미리 확인해 드립니다."),
        ],
    },
    {
        "slug": "tunnel",
        "nav": "터널·교량",
        "eyebrow": "터널 벽면세척 · 교량점검 · 도로차단",
        "h1": "터널 벽면세척 · 교량점검<br><span class=\"hl\">차로통제 전문</span>",
        "lead": "터널 물청소, 교량 신축이음·방호벽 보수, 고소작업차 지원까지. 작업 차량이 들어가는 동안 차로를 안전하게 비워 두는 일만 합니다.",
        "title": "터널 벽면세척 · 교량점검 도로차단 배차 | 싸인카·TMA | 전국 도로차단 서비스",
        "desc": "터널 벽면세척·교량점검 현장 도로차단 배차. 500m·300m·100m·50m 단계 표지판, X자 LED 싸인카, TMA 후방 방호, 전담 신호수. 배치도 무료. 010-4189-0001.",
        "area": ["터널 벽면세척", "교량 신축이음 보수", "방호벽 보수", "고소작업차 지원", "교량점검차 지원", "전국 고속도로·국도"],
        "cases": [
            ("seongju-tunnel-wallwash-20261210.jpg", "경북 성주 · 터널 벽면세척", "성주터널 벽면세척 500m 표지판·싸인카",
             "터널 벽면 물청소 구간. 500m·300m·100m·50m 표지판과 속도제한 40, X자 LED 싸인카, 라바콘 테이퍼, 입구 전담 신호수 경광봉·적색 깃발까지 단계별로 세웠습니다."),
            ("damyang-daegok-tunnel.jpg", "전남 담양 · 국도24호선", "담양 대곡터널 굴삭기 작업",
             "터널 진입 전 구간 굴삭기 작업. 500m부터 해제까지 단계별 표지판과 TMA 2대, 로봇신호수로 차선을 규제했습니다."),
            ("gwangyang-namdo-bridge.jpg", "전남 광양 · 섬진강", "광양 남도대교 교량점검",
             "섬진강 아치교 교량점검차 지원. 500m·100m·60km 순차 감속과 사인카 편도 교행으로 점검 구간을 확보했습니다."),
        ],
        "intro": [
            "터널 벽면세척은 <b>물청소 차량이 터널 안을 따라 움직이기 때문에 통제 구간도 같이 움직입니다</b>. 그래서 표지판을 한 번 세우고 끝내는 것이 아니라, 작업 위치에 맞춰 라바콘과 싸인카를 단계적으로 옮겨야 합니다. 저희는 입구 신호수와 이동 통제를 나눠 운영합니다.",
            "교량점검·신축이음 보수는 고소작업차가 차로를 차지하는 시간이 길어 TMA 후방 방호가 필수입니다. 왕복 2차로 교량은 편측 차단 후 교행 운영으로, 왕복 4차로 이상은 1개 차로만 막고 나머지 차로를 살려 두는 방식으로 구성합니다.",
        ],
        "faq": [
            ("터널 작업은 야간에 하나요?", "터널 벽면세척은 주간에 하기도 하고, 교통량이 많은 터널은 야간에 합니다. 야간에는 벌룬 조명과 점멸등을 추가하고 야간 단가가 적용됩니다."),
            ("터널 안쪽은 어떻게 통제하나요?", "입구 500m 전부터 예고판을 세우고, 터널 내부는 라바콘과 LED 싸인카로 차로를 좁힌 뒤 작업 차량 뒤에 TMA를 붙입니다. 출구 전방에는 해제 표지를 반드시 넣습니다."),
        ],
    },
]

SLUGS = [r["slug"] for r in REGIONS]

CSS = """
:root{
  --bg:#070c14;--bg-soft:#0b1421;--panel:#0e1929;--panel-2:#122135;--line:rgba(255,255,255,.10);--line-2:rgba(255,255,255,.18);
  --txt:#e9eef7;--muted:#9aa9bd;--dim:#8595ab;--yellow:#ffd21e;--yellow-2:#ffb400;--orange:#ff7a18;--green:#3ddc84;--red:#ff8a6a;
  --radius:18px;--maxw:1080px;--shadow:0 18px 44px rgba(0,0,0,.45);
}
html[data-theme="light"]{
  --bg:#ffffff;--bg-soft:#f6f8fb;--panel:#ffffff;--panel-2:#f8fafc;--line:#e2e8f0;--line-2:#cbd5e1;
  --txt:#0f172a;--muted:#475569;--dim:#64748b;--yellow:#f59e0b;--yellow-2:#d97706;--orange:#ea580c;--green:#16a34a;--red:#dc2626;
  --shadow:0 16px 40px rgba(15,23,42,.10);
}
*,*::before,*::after{box-sizing:border-box}
[hidden]{display:none!important}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--txt);
  font-family:"Pretendard Variable",Pretendard,"Noto Sans KR",-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;
  line-height:1.55;letter-spacing:-.02em;word-break:keep-all;-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}
a{color:inherit;text-decoration:none}
.wrap{width:100%;max-width:var(--maxw);margin:0 auto;padding:0 16px}
.hazard{height:5px;background:repeating-linear-gradient(135deg,var(--yellow) 0 14px,#0a0f18 14px 28px)}
html[data-theme="light"] .hazard{background:repeating-linear-gradient(135deg,var(--yellow) 0 14px,#f8fafc 14px 28px)}

/* header */
.top{position:sticky;top:0;z-index:50;background:color-mix(in srgb,var(--bg) 86%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.top-in{display:flex;align-items:center;gap:10px;height:56px}
.brand{display:flex;align-items:center;gap:8px;font-size:13.5px;font-weight:900;letter-spacing:-.04em}
.brand img{width:28px;height:28px;border-radius:8px;box-shadow:0 0 0 1px var(--line-2)}
.brand em{display:block;font-style:normal;font-size:10px;font-weight:800;color:var(--yellow);letter-spacing:0}
.top-act{margin-left:auto;display:flex;align-items:center;gap:6px}
.theme-btn{width:36px;height:36px;display:grid;place-items:center;border-radius:10px;border:1px solid var(--line-2);background:transparent;color:var(--txt);font-size:15px;cursor:pointer}
.top-call{display:inline-flex;align-items:center;gap:6px;min-height:36px;padding:0 12px;border-radius:10px;background:var(--green);color:#04230f;font-size:12.5px;font-weight:900;letter-spacing:-.02em}
html[data-theme="dark"] .top-call{color:#04230f}
.top-nav{display:none}
@media (min-width:820px){ .top-nav{display:flex;gap:14px;margin-left:18px;font-size:12.5px;font-weight:800;color:var(--muted)} .top-nav a:hover{color:var(--txt)} }

/* hero */
.hero{position:relative;padding:26px 0 22px;overflow:hidden}
.hero::before{content:"";position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(680px 340px at 82% 0%,rgba(255,210,30,.13),transparent 62%),radial-gradient(520px 300px at 0% 100%,rgba(61,220,132,.10),transparent 65%)}
html[data-theme="light"] .hero::before{background:radial-gradient(680px 340px at 82% 0%,rgba(245,158,11,.16),transparent 62%),radial-gradient(520px 300px at 0% 100%,rgba(22,163,74,.10),transparent 65%)}
.hero-in{position:relative}
.eyebrow{display:inline-flex;align-items:center;gap:6px;padding:5px 11px;border-radius:999px;border:1px solid rgba(255,210,30,.45);background:rgba(255,210,30,.10);color:var(--yellow);font-size:11px;font-weight:900;letter-spacing:-.01em}
html[data-theme="light"] .eyebrow{border-color:rgba(217,119,6,.45);color:#b45309;background:rgba(217,119,6,.08)}
h1{margin:12px 0 0;font-size:clamp(26px,7.4vw,44px);line-height:1.24;font-weight:900;letter-spacing:-.05em}
h1 .hl{background:linear-gradient(100deg,var(--yellow),var(--yellow-2) 45%,var(--orange));-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{margin:11px 0 0;font-size:14px;line-height:1.6;font-weight:600;color:var(--muted);max-width:40em}
.lead b{color:var(--txt)}
.points{list-style:none;display:grid;gap:5px;margin:13px 0 0;padding:0}
.points li{position:relative;padding-left:17px;font-size:12.5px;font-weight:700;color:var(--muted)}
.points li::before{content:"✓";position:absolute;left:0;top:-1px;font-weight:900;color:var(--green)}
.points b{color:var(--txt)}
.oneshot{display:flex;flex-wrap:wrap;align-items:center;gap:4px 6px;margin:12px 0 0;font-size:12.5px;font-weight:800;letter-spacing:-.025em;color:var(--muted)}
.oneshot b{display:inline-flex;align-items:center;gap:4px;padding:4px 9px;border-radius:999px;border:1px solid rgba(61,220,132,.45);background:rgba(61,220,132,.12);color:#9fe9be;font-weight:900;white-space:nowrap}
.oneshot b::before{content:"✓";font-size:10.5px;color:var(--green)}
.oneshot span{margin-left:2px;font-size:11.5px;font-weight:700;color:var(--dim);white-space:nowrap}
html[data-theme="light"] .oneshot{color:#334155}
html[data-theme="light"] .oneshot b{border-color:rgba(22,163,74,.45);background:rgba(22,163,74,.10);color:#14532d}
html[data-theme="light"] .oneshot b::before{color:#15803d}
.cta{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:16px 0 0}
.cta a,.cta button{display:inline-flex;align-items:center;justify-content:center;gap:7px;min-height:52px;padding:0 12px;border-radius:14px;border:1px solid transparent;font-family:inherit;font-size:14px;font-weight:900;letter-spacing:-.03em;cursor:pointer}
.cta .c-call{grid-column:1/-1;background:linear-gradient(135deg,var(--yellow),var(--yellow-2) 55%,var(--orange));color:#1b1204;box-shadow:0 12px 28px rgba(255,158,0,.28)}
html[data-theme="light"] .cta .c-call{box-shadow:0 12px 28px rgba(245,158,11,.24)}
.cta .c-kakao{background:#fee500;color:#3b2f00}
html[data-theme="dark"] .cta .c-kakao{background:#2a2410;color:#ffe066;border-color:rgba(255,210,30,.55)}
.cta .c-form{background:transparent;color:var(--txt);border-color:var(--line-2)}
.cta .c-form:hover{border-color:var(--green)}
.area{margin:14px 0 0;display:flex;flex-wrap:wrap;gap:5px}
.area span{padding:4px 9px;border-radius:999px;border:1px solid var(--line);background:var(--panel);font-size:11px;font-weight:800;color:var(--muted)}

/* section */
.sec{padding:26px 0 8px}
.sec-h{display:flex;align-items:baseline;gap:9px;margin:0 0 4px}
.sec-h h2{margin:0;font-size:19px;font-weight:900;letter-spacing:-.045em}
.sec-h span{font-size:11.5px;font-weight:800;color:var(--dim)}
.sec-p{margin:6px 0 14px;font-size:12.5px;font-weight:600;color:var(--muted);line-height:1.6}

/* cases */
.cases{display:grid;gap:12px}
@media (min-width:760px){ .cases{grid-template-columns:repeat(3,1fr)} }
.case{margin:0;border-radius:16px;overflow:hidden;border:1px solid var(--line);background:var(--panel);box-shadow:var(--shadow)}
.case img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}
.case figcaption{padding:11px 13px 13px}
.case-cat{display:inline-block;font-size:10.5px;font-weight:900;color:var(--yellow)}
html[data-theme="light"] .case-cat{color:#b45309}
.case h3{margin:4px 0 5px;font-size:14px;font-weight:900;letter-spacing:-.035em;line-height:1.35}
.case p{margin:0;font-size:12px;font-weight:600;color:var(--muted);line-height:1.55}

/* price */
.price-box{border:1px solid var(--line);border-radius:16px;background:var(--panel);overflow:hidden;box-shadow:var(--shadow)}
table{width:100%;border-collapse:collapse;font-size:12.5px}
caption{text-align:left;padding:12px 14px 8px;font-size:12px;font-weight:900;color:var(--muted)}
th,td{padding:9px 10px;border-top:1px solid var(--line);text-align:left;font-weight:700}
thead th{border-top:0;font-size:11px;color:var(--dim);font-weight:900;background:var(--bg-soft)}
tbody th{font-weight:900}
td.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.price-note{margin:0;padding:11px 14px 13px;border-top:1px solid var(--line);font-size:11px;font-weight:700;line-height:1.55;color:var(--dim)}
.price-note b{color:var(--txt)}
.setline{margin:12px 0 0;padding:11px 13px;border-radius:12px;border:1px dashed rgba(245,158,11,.55);background:rgba(245,158,11,.08);font-size:11.5px;font-weight:800;line-height:1.55;color:#7c2d12}
html[data-theme="dark"] .setline{color:#ffe6a1}
.setline b{color:#b45309}
html[data-theme="dark"] .setline b{color:#ffe066}

/* free tools */
.tools{display:grid;gap:10px}
@media (min-width:700px){ .tools{grid-template-columns:1fr 1fr} }
.tool{display:flex;align-items:center;gap:12px;padding:14px;border-radius:16px;border:1px solid var(--line);background:var(--panel);box-shadow:var(--shadow);transition:border-color .16s,transform .12s}
.tool:hover{border-color:var(--green);transform:translateY(-2px)}
.tool .ico{flex:0 0 auto;width:44px;height:44px;display:grid;place-items:center;border-radius:13px;font-size:20px;background:rgba(61,220,132,.14);border:1px solid rgba(61,220,132,.35)}
.tool .ico .i-svg{width:28px;height:28px;display:block}
.tool .ico.map{color:#facc15;background:rgba(250,204,21,.13);border-color:rgba(250,204,21,.42)}
html[data-theme="light"] .tool .ico.map{color:#b45309;background:rgba(245,158,11,.11);border-color:rgba(217,119,6,.42)}
.tool .ico.doc{color:#34d399;background:rgba(52,211,153,.13);border-color:rgba(52,211,153,.40)}
html[data-theme="light"] .tool .ico.doc{color:#047857;background:rgba(5,150,105,.10);border-color:rgba(5,150,105,.40)}
.tool b{display:block;font-size:13.5px;font-weight:900;letter-spacing:-.035em}
.tool span{display:block;margin-top:2px;font-size:11.5px;font-weight:700;color:var(--muted);line-height:1.45}
.tool .go{margin-left:auto;flex:0 0 auto;color:var(--green);font-weight:900;font-size:13px}

/* copy blocks */
.copy p{margin:0 0 11px;font-size:13px;font-weight:600;line-height:1.75;color:var(--muted)}
.copy p b{color:var(--txt);font-weight:900}
.faq{margin:4px 0 0;display:grid;gap:8px}
.faq details{border:1px solid var(--line);border-radius:13px;background:var(--panel);padding:0 13px}
.faq summary{padding:12px 0;font-size:12.5px;font-weight:900;cursor:pointer;list-style:none;display:flex;gap:7px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::before{content:"Q";color:var(--yellow);font-weight:900}
html[data-theme="light"] .faq summary::before{color:#b45309}
.faq .a{margin:0 0 12px;padding-left:16px;font-size:12px;font-weight:600;line-height:1.65;color:var(--muted)}
.faq details[open] summary{border-bottom:1px solid var(--line);margin-bottom:9px}

/* other regions */
.regions{display:flex;flex-wrap:wrap;gap:7px;margin:6px 0 0}
.regions a{padding:8px 12px;border-radius:999px;border:1px solid var(--line-2);background:var(--panel);font-size:12px;font-weight:800;color:var(--muted)}
.regions a:hover{border-color:var(--yellow);color:var(--txt)}
.regions a[aria-current]{border-color:var(--yellow);background:rgba(255,210,30,.14);color:var(--txt)}
html[data-theme="light"] .regions a[aria-current]{background:rgba(217,119,6,.12);border-color:#d97706}

/* bottom cta */
.bottom{margin:26px 0 0;padding:18px 15px;border-radius:18px;border:1px solid rgba(255,210,30,.4);background:linear-gradient(155deg,rgba(255,210,30,.13),rgba(9,17,29,.5));text-align:center}
html[data-theme="light"] .bottom{background:linear-gradient(155deg,rgba(245,158,11,.12),#fffdf7);border-color:rgba(217,119,6,.42)}
.bottom b{display:block;font-size:16px;font-weight:900;letter-spacing:-.04em}
.bottom span{display:block;margin:5px 0 12px;font-size:12px;font-weight:700;color:var(--muted);line-height:1.55}
.bottom .row{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.bottom .row a{display:inline-flex;align-items:center;justify-content:center;min-height:48px;border-radius:13px;font-size:13.5px;font-weight:900}
.bottom .row .b-call{grid-column:1/-1;background:var(--green);color:#04230f}
.bottom .row .b-kakao{background:#fee500;color:#3b2f00}
html[data-theme="dark"] .bottom .row .b-kakao{background:#2a2410;color:#ffe066;border:1px solid rgba(255,210,30,.55)}
.bottom .row .b-form{border:1px solid var(--line-2);color:var(--txt)}

/* footer */
footer{margin-top:28px;padding:20px 0 calc(26px + env(safe-area-inset-bottom));border-top:1px solid var(--line);background:var(--bg-soft)}
footer p{margin:0 0 6px;font-size:11px;font-weight:700;line-height:1.6;color:var(--dim)}
footer b{color:var(--txt)}
footer a{text-decoration:underline;text-decoration-color:var(--line-2);text-underline-offset:2px}
.f-nav{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 10px;font-size:11.5px;font-weight:800;color:var(--muted)}
"""

THEME_BOOT = """
<script>
/* 화면 모드 : ?theme=light|dark → 저장값 → 기본 야간(휴대폰) / PC는 시간대 자동 (메인과 같은 규칙) */
(function(){
  var root=document.documentElement,th="";
  try{var m=/[?&]theme=(light|dark)/.exec(location.search||"");if(m){th=m[1];}}catch(e){}
  if(!th){try{th=sessionStorage.getItem("chadan_theme")||"";}catch(e){}}
  if(th!=="light"&&th!=="dark"){
    var isMobile=false;
    try{
      var ua=navigator.userAgent||"",vw=window.innerWidth||0;
      if(/Mobi|Android|iPhone|iPad|iPod/i.test(ua)||(vw>0&&vw<=900)){isMobile=true;}
    }catch(e){}
    var h=NaN;
    try{h=parseInt(new Intl.DateTimeFormat("en-US",{timeZone:"Asia/Seoul",hour:"2-digit",hourCycle:"h23"}).format(new Date()),10);}catch(e){h=NaN;}
    if(isNaN(h)){h=(new Date().getUTCHours()+9)%24;}
    th=isMobile?"dark":((h>=6&&h<18)?"light":"dark");
  }
  root.setAttribute("data-theme",th);
})();
</script>
"""


def esc(t):
    return html.escape(t, quote=True)


def region_nav(cur):
    out = []
    for r in REGIONS:
        cur_attr = ' aria-current="page"' if r["slug"] == cur else ""
        out.append('<a href="/%s/"%s>%s</a>' % (r["slug"], cur_attr, esc(r["nav"])))
    return "\n        ".join(out)


def build(region):
    slug = region["slug"]
    url = "https://chadan.co.kr/%s/" % slug
    cases = "\n".join(
        """        <figure class="case">
          <img src="/img/cases/{img}" alt="{alt}" loading="lazy" decoding="async" width="1000" height="750">
          <figcaption>
            <span class="case-cat">{cat}</span>
            <h3>{title}</h3>
            <p>{desc}</p>
          </figcaption>
        </figure>""".format(
            img=c[0], alt=esc(c[2] + " — " + c[1] + " 현장 사진"), cat=esc(c[1]),
            title=esc(c[2]), desc=esc(c[3]))
        for c in region["cases"])

    rows = "\n".join(
        '            <tr><th scope="row">%s</th><td>%s</td><td class="num">%s원</td><td class="num">%s원</td></tr>'
        % (p[0], p[1], p[2], p[3]) for p in PRICES)

    intro = "\n".join("        <p>%s</p>" % p for p in region["intro"][:1])
    faq = "\n".join(
        """        <details>
          <summary>%s</summary>
          <p class="a">%s</p>
        </details>""" % (esc(q), a) for q, a in region["faq"])
    area = "\n        ".join("<span>%s</span>" % esc(a) for a in region["area"])

    ld = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": "전국 도로차단 서비스 · 일등도로안전",
        "url": url,
        "telephone": "+82-10-4189-0001",
        "image": "https://chadan.co.kr/og-main.jpg",
        "description": region["desc"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "선화1로 76",
            "addressLocality": "익산시",
            "addressRegion": "전북",
            "addressCountry": "KR",
        },
        "areaServed": [{"@type": "Place", "name": a} for a in region["area"]],
        "openingHoursSpecification": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "00:00",
            "closes": "23:59",
        },
        "priceRange": "TMA1 50만원~ / 1대·1일",
    }

    return """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{kw}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta name="theme-color" content="#070c14">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="전국 도로차단 서비스">
<meta property="og:image" content="https://chadan.co.kr/og-main.jpg">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://chadan.co.kr/og-main.jpg">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
{boot}
<style>{css}</style>
<script type="application/ld+json">{ld}</script>
<script src="/ref-track.js"></script>
</head>
<body>
<div class="hazard" aria-hidden="true"></div>

<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="/" aria-label="전국 도로차단 서비스 메인">
      <img src="/brand-icon-72.png" alt="" width="28" height="28" decoding="async">
      <span>전국 도로차단 서비스<em>{nav} 전용 페이지</em></span>
    </a>
    <nav class="top-nav" aria-label="주요 메뉴">
      <a href="/#cases">시공 사례</a>
      <a href="/#pricing">단가표</a>
      <a href="/#dbp">차단 배치도</a>
      <a href="/free.html">공무팀 서류</a>
      <a href="/partner.html">파트너 5%</a>
    </nav>
    <div class="top-act">
      <button type="button" class="theme-btn" id="themeBtn" aria-label="주간·야간 화면 바꾸기">🌙</button>
      <a class="top-call" href="tel:{tel}">📞 전화</a>
    </div>
  </div>
</header>

<main id="top">
  <section class="hero">
    <div class="wrap hero-in">
      <span class="eyebrow">📍 {eyebrow}</span>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <p class="oneshot"><b>직접 배차</b> · <b>대체 배차</b> · <b>배치도·서류 원스톱</b><span>중개 앱이 아닙니다</span></p>
      <div class="cta">
        <a class="c-call" href="tel:{tel}">📞 {tel_txt} 바로 전화</a>
        <a class="c-kakao" href="{kakao}" target="_blank" rel="noopener">💬 카카오톡 1:1 상담</a>
        <a class="c-form" href="/#top">🚨 간편 배차 접수</a>
      </div>
      <div class="area" aria-label="배차 가능 지역">
        {area}
      </div>
    </div>
  </section>

  <section class="sec" id="cases">
    <div class="wrap">
      <div class="sec-h"><h2>실제 {nav} 현장 사진</h2><span>직접 수행</span></div>
      <p class="sec-p">같은 도로 유형에서 저희가 직접 세운 현장입니다. 사진을 누르면 메인의 전체 시공 사례로 이어집니다.</p>
      <div class="cases">
{cases}
      </div>
    </div>
  </section>

  <section class="sec" id="pricing">
    <div class="wrap">
      <div class="sec-h"><h2>단가표 요약</h2><span>1대 · 1일 · VAT 별도</span></div>
      <p class="sec-p">대수와 주·야간만 정해지면 총액이 나옵니다. 대수를 모르셔도 현장 주소·연락처만 주시면 저희가 산정합니다.</p>
      <div class="price-box">
        <table>
          <caption>2026년 11월 기준 참고 단가 (VAT 별도)</caption>
          <thead><tr><th scope="col">장비 · 인력</th><th scope="col">규격</th><th scope="col" style="text-align:right">주간</th><th scope="col" style="text-align:right">야간</th></tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>
        <p class="price-note">야간 배차 시 <b>야간 벌룬 조명 기본 1~2기 무료 지원</b>(현장 협의) · 안전펜스·표지판은 별도 협의 · 현장 여건과 통제 구간 길이에 따라 대수가 달라집니다.</p>
      </div>
      <p class="setline">🎁 고속도로 5대 세트(하루·1일) = TMA1 3대 + TMA3 1대 + PLCS 1대 → 정상 <b>330만 원</b>, 세트 할인 <b>320만 원</b> (야간 380만 → <b>370만</b>)</p>
    </div>
  </section>

  <section class="sec" id="free">
    <div class="wrap">
      <div class="sec-h"><h2>무료로 먼저 쓰세요</h2><span>가입 · 결제 없음</span></div>
      <p class="sec-p">배차를 안 하셔도 됩니다. 배치도와 서류는 그대로 가져가 쓰세요.</p>
      <div class="tools">
        <a class="tool" href="/#dbp">
          <span class="ico map" aria-hidden="true">{ico_map}</span>
          <span><b>경찰서 제출용 차단 배치도</b><span>도로 유형·차단 형태만 고르면 국토교통부 지침 기준 도면 · A4 인쇄/PDF</span></span>
          <span class="go" aria-hidden="true">→</span>
        </a>
        <a class="tool" href="/free.html">
          <span class="ico doc" aria-hidden="true">{ico_doc}</span>
          <span><b>공무팀 무료 서류</b><span>도로공사 신고서 문구 · 비목 판정 · 품목별 견적서 · 수정 가능한 원본</span></span>
          <span class="go" aria-hidden="true">→</span>
        </a>
      </div>
    </div>
  </section>

  <section class="sec" id="about">
    <div class="wrap">
      <div class="sec-h"><h2>{nav} 현장, 이렇게 봅니다</h2><span>현장 기준</span></div>
      <div class="copy">
{intro}
      </div>
    </div>
  </section>

  <section class="sec" id="regions">
    <div class="wrap">
      <div class="sec-h"><h2>다른 지역 · 작업 페이지</h2><span>전국 9곳</span></div>
      <nav class="regions" aria-label="지역별 페이지">
        {regionnav}
      </nav>
    </div>
  </section>

  <section class="wrap">
    <div class="bottom">
      <b>{nav} 현장, 지금 전화로 확인하세요</b>
      <span>현장 주소와 연락처만 남기면 필요한 TMA·싸인카 대수와 신호수 인원을 산정해 바로 전화드립니다. 24시간 접수.</span>
      <div class="row">
        <a class="b-call" href="tel:{tel}">📞 {tel_txt}</a>
        <a class="b-kakao" href="{kakao}" target="_blank" rel="noopener">💬 카톡 상담</a>
        <a class="b-form" href="/#top">🚨 간편 배차 접수</a>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <nav class="f-nav" aria-label="사이트 링크">
      <a href="/">메인</a>
      <a href="/#cases">시공 사례</a>
      <a href="/#pricing">단가표</a>
      <a href="/#dbp">차단 배치도</a>
      <a href="/free.html">공무팀 서류</a>
      <a href="/partner.html">파트너 5%</a>
      <a href="https://blog.naver.com/qkdcjfdnjs" target="_blank" rel="noopener">블로그</a>
    </nav>
    <p><b>일등도로안전</b> · 대표 방철원 · 사업자등록번호 612-26-15475 · 전북 익산시 선화1로 76</p>
    <p>대표전화 <a href="tel:{tel}">{tel_txt}</a> · 24시간 전국 통합배차 · 도로차단 · TMA · PLCS · 신호수</p>
    <p>경찰서 도로공사 신고서와 도로점용허가의 신고인·신청인은 시공사(발주처)입니다. 저희는 서류 작성 지원과 절차 안내를 하며 접수·허가의 주체가 되지 않습니다.</p>
  </div>
</footer>

<script>
(function(){{
  var btn=document.getElementById("themeBtn");
  if(!btn){{return;}}
  function paint(){{
    var dark=document.documentElement.getAttribute("data-theme")!=="light";
    btn.textContent=dark?"🌙":"☀️";
    btn.setAttribute("aria-label",dark?"주간(화이트) 화면으로 바꾸기":"야간(다크) 화면으로 바꾸기");
  }}
  btn.addEventListener("click",function(){{
    var next=document.documentElement.getAttribute("data-theme")==="light"?"dark":"light";
    document.documentElement.setAttribute("data-theme",next);
    try{{sessionStorage.setItem("chadan_theme",next);}}catch(e){{}}
    try{{var m=document.querySelector('meta[name="theme-color"]');if(m){{m.setAttribute("content",next==="light"?"#ffffff":"#070c14");}}}}catch(e){{}}
    paint();
  }});
  paint();
}})();
</script>
</body>
</html>
""".format(
        title=esc(region["title"]), desc=esc(region["desc"]),
        kw=esc(" ".join([region["nav"] + " 도로차단", region["nav"] + " 싸인카", region["nav"] + " 사인카 대여", region["nav"] + " TMA", "도로차단 차량", "교통통제 배차"])),
        url=url, boot=THEME_BOOT, css=CSS,
        ld=json.dumps(ld, ensure_ascii=False, indent=1),
        nav=esc(region["nav"]), eyebrow=esc(region["eyebrow"]), h1=region["h1"],
        lead=region["lead"], tel=TEL, tel_txt=TEL_TXT, kakao=KAKAO,
        area=area, cases=cases, rows=rows, intro=intro, faq=faq,
        ico_map=ICO_MAP, ico_doc=ICO_DOC,
        regionnav=region_nav(slug),
    )


def main():
    for r in REGIONS:
        d = os.path.join(OUT_ROOT, r["slug"])
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, "index.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(build(r))
        print("wrote", os.path.relpath(path, OUT_ROOT))


if __name__ == "__main__":
    main()
