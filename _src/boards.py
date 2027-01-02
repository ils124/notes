# 홈페이지 시술 페이지(bo_table) → 아래쪽에 붙일 노트(slug) 순서
# 새 노트를 만들면 여기 해당 시술 페이지 줄에 slug만 추가 → boards.json → 홈페이지가 몇 시간 안에 자동 반영
BOARDS = {
 '13_1': ['summer-treatments-hyperhidrosis'],
 '5_1': ['acne-marks-red-brown','acne-causes-diet-milk', 'acne-home-cleansing', 'acne-comedones'],
 '5_2': ['acne-causes-diet-milk', 'acne-comedones', 'men-treatment-tier'],
 '7_3': ['blackhead-removal','acne-comedones'],
 '8_4': ['before-blind-date-treatments','acne-comedones'],
 '12_2': ['men-beard-laser-hair-removal','men-treatment-tier'],
 '3_1': ['eye-ulthera-under-eye-fat','thirties-first-treatments','ulthera-who-fits','ulthera-skinbotox-combo','aging-4-areas-lift-fill','lifting-aftercare-shots','parents-anti-aging-4','age-group-treatments', 'lifting-ultrasound-rf-basics', 'ulthera-pain-design', 'peanut-face-lifting-volume', 'anti-aging-4050', 'ulthera-600-shots','ultrasound-lifting-timeline','hifu-side-effects','eye-ultrasound-lifting','ultrasound-vs-rf'],  # 울쎄라
 '3_3': ['thirties-first-treatments','eye-ulthera-under-eye-fat','volnewmer-continuous-shots','lifting-aftercare-shots','volnewmer-rejuran-juvelook-3','volnewmer-procedure', 'lifting-ultrasound-rf-basics', 'eye-wrinkle-dark-circle-4', 'ulthera-pain-design', 'anti-aging-4050', 'thermage-vs-volnewmer', 'volnewmer-red-4050','ultrasound-vs-rf','facial-bone-aging'],                  # 볼뉴머
 '3_6': ['titanium-lifting-modes-cautions', 'titanium-salivary-botox','titanium-lifting','facial-bone-aging'],                  # 티타늄리프팅
 '3_2': ['shurink-universe-tips','masseter-botox-cautions','value-treatments-5', 'shurink-guide','hifu-side-effects','ultrasound-lifting-timeline'],       # 슈링크유니버스
 '2_5': ['skin-botox-units-laser-order','facial-flushing-rosacea-causes','ulthera-skinbotox-combo','repeat-treatments-5','skin-botox-onset-duration','botox-3-areas-cycle', 'retinol-onset-side-effects', 'skin-botox-one-treatment', 'skin-botox-cautions', 'pre-wedding-quick-treatments', 'botox-resistance', 'value-treatments-5', 'skin-botox'],                                            # 스킨보톡스
 '6_2': ['thirties-first-treatments','botox-stop-laser-thin-skin','subtle-treatments-4','masseter-botox-cautions','botox-3-areas-cycle', 'botox-side-effects-prevention', 'botox-resistance', 'masseter-botox', 'botox-duration', 'botox-mechanism', 'titanium-salivary-botox','overdone-treatments-5','botox-forehead-glabella-crowsfeet','skin-botox'],        # 보톡스
 '2_4': ['painless-rejuran','pn-skinbooster'],                     # 무통스킨부스터
 '8_1': ['skin-barrier-recovery-ceramide','skin-booster-types-pain-order','sylfirm-rejuran-ulthera-skinbotox','repeat-treatments-5','winter-treatments-4','retinol-onset-side-effects', 'rejuran-hb-2cc-coverage', 'dark-circle-rejuran-eye', 'pre-wedding-quick-treatments', 'skin-treatments-21', 'pn-skinbooster','rejuran-hb-plus','painless-rejuran'],   # 리쥬란
 '8_2': ['skin-booster-types-pain-order','hydration-treatments'],                                  # 엑소좀
 '7_4': ['skin-barrier-recovery-ceramide','before-blind-date-treatments','face-washing-method','vaseline-face-wrinkle','pore-home-habits-5','winter-dry-skin-homecare','vitamin-c-serum-morning-order','towel-skin-care', 'acne-home-cleansing', 'daiso-skincare-ingredients', 'sunscreen-amount-spf-pa', 'madecassol-gel-use', 'sunscreen-guide', 'acne-comedones', 'face-massage-myths', 'repair-cream-4', 'skin-treatments-21', 'hydration-treatments'],                                  # 피부관리
 '4_1': ['acne-marks-red-brown','tranexamic-acid-melasma-pill','melasma-causes-hormone-sun','even-tone-glow-5','toning-interval-pigment-types','vitamin-c-serum-morning-order','sunscreen-amount-spf-pa', 'sunscreen-guide', 'skin-brightening-guide', 'laser-toning','photoaging'],                             # 기미/잡티/주근깨
 '4_2': ['parents-anti-aging-4','flat-warts-removal', 'seborrheic-keratosis'],                                  # 점·비립종·사마귀·쥐젖
 '7_1': ['pore-treatment-sessions-effect','blackhead-removal','pore-home-habits-5','pore-causes-treatments','juvelook-dermashine-pores', 'home-pore-care', 'smooth-skin-order','sylfirm-x'],                         # 모공/흉터/피부결
 '7_5': ['acne-marks-red-brown','pore-treatment-sessions-effect','facial-flushing-rosacea-causes','tranexamic-acid-melasma-pill','melasma-causes-hormone-sun','juvelook-nodule-injector-combo','sylfirm-rejuran-ulthera-skinbotox','pore-causes-treatments','sylfirm-x','smooth-skin-order'],                         # 실펌X
 '8_3': ['juvelook-injection-methods-pain','skin-booster-types-pain-order','juvelook-nodule-injector-combo','juvelook-volume-before-after','aging-4-areas-lift-fill','volnewmer-rejuran-juvelook-3','juvelook-volume-nasolabial','age-group-treatments', 'juvelook-volume-cheek', 'juvelook-dermashine-pores', 'collagen-booster-types', 'radiesse-vs-juvelook-volume', 'eye-wrinkle-dark-circle-4', 'peanut-face-lifting-volume', 'juvelook-volume-procedure', 'nasolabial-fold-3-types','pdlla-juvelook'],              # 쥬베룩
 '6_1': ['nasolabial-fold-4-types-natural','juvelook-volume-before-after','juvelook-volume-nasolabial','filler-vascular-occlusion', 'ha-filler-longevity', 'juvelook-volume-procedure', 'nasolabial-fold-3-types'],                              # 필러
 '8_7': ['winter-dry-skin-homecare','inner-dryness-ha-booster-test', 'ha-skinbooster-revive'],                              # 벨로테로 리바이브
 '8_5': ['retouo-where-to-inject','retouo-10-questions'],                                  # 리투오
 '3_4': ['nasolabial-fold-4-types-natural','overdone-treatments-5'],
 '2_2': ['winter-treatments-4','neck-wrinkle-filler', 'neck-wrinkles'],                         # 이마주름·목주름 필러
 '2_1': ['filler-vascular-occlusion', 'ha-filler-longevity'],                                    # 입술필러
 '3_7': ['radiesse-vs-juvelook-volume', 'collagen-booster-types', 'radiesse-collagen', 'pre-wedding-quick-treatments'],                          # 레디어스                                 # 실리프팅
 '12_1': ['even-tone-glow-5','subtle-treatments-4'],
}

# 홈페이지 시술 페이지 번호표 (새 노트를 만들 때 시술명으로 찾아 위 BOARDS에 slug 추가)
BOARD_NAMES = {
 '2_1':'입술필러','2_2':'이마주름·목주름 필러','2_3':'심부볼 타파 패키지','2_4':'무통 스킨부스터','2_5':'스킨보톡스',
 '3_1':'울쎄라','3_2':'슈링크 유니버스','3_3':'볼뉴머·아이볼뉴머','3_4':'실리프팅·민트실','3_6':'티타늄 리프팅','3_7':'레디어스',
 '4_1':'기미·잡티·주근깨 토닝','4_2':'점·비립종·편평사마귀·쥐젖','5_1':'여드름·아큐레이저','5_2':'에토좀 골드PTT',
 '6_1':'필러','6_2':'보톡스·사각턱·승모근','7_1':'모공·여드름 흉터','7_2':'예스필','7_3':'블랙필','7_4':'피부관리·아쿠아필','7_5':'실펌X',
 '8_1':'리쥬란·리쥬란HB플러스','8_2':'엑소좀 ASCE+','8_3':'쥬베룩','8_4':'플라필','8_5':'리투오','8_6':'고우리','8_7':'벨로테로 리바이브',
 '12_1':'여성 레이저 제모','12_2':'남성 수염 제모','13_1':'바디 관리·다한증 보톡스',
}
