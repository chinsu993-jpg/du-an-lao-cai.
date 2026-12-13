# Mô hình thành công: điều khoản khách hàng & đối tác của các bên bán tour của công ty khác (đại lý, sàn, affiliate) — bài học cho Trip Xin Chào

> Ngày nghiên cứu: 13/12/2026. **Giới hạn quan trọng:** trong phiên này, hệ thống mạng chặn truy cập trực tiếp (WebFetch) tới getyourguide.com, klook.com, viator.com, assets.contentstack.io (cả file PDF điều khoản nhà cung cấp GYG bản V20261001). Toàn bộ dữ liệu dưới đây lấy từ đoạn trích kết quả tìm kiếm (search snippets) của trang chính thức và nguồn thứ cấp — **chưa đối chiếu được nguyên văn đầy đủ**. Các câu trích "…" là đoạn trích mà công cụ tìm kiếm trả về; cần kiểm tra lại trên trang gốc trước khi dùng làm căn cứ pháp lý. Muốn đọc đầy đủ, cần cho phép các domain trên trong network settings của phiên.

## 1. Vai trò pháp lý, tiền, hủy/hoàn, trách nhiệm trong điều khoản khách hàng của các sàn/đại lý

### Takeaway
Mô hình chuẩn của sàn tour (GetYourGuide, Klook, Viator, Trip.com) là: sàn **đứng tên bán/thu tiền nhưng tự định vị là "đại lý thương mại" (commercial agent) của nhà điều hành**, hợp đồng dịch vụ là giữa khách và nhà điều hành; chính sách hủy mặc định đơn giản (GYG: >24h hoàn 100%, ≤24h/no-show 0%) nhưng cho phép từng tour ghi đè; hoàn tiền về phương thức thanh toán gốc. Tuy nhiên, khi bán **trọn gói (package)** thì luật nhiều nơi buộc người bán chịu trách nhiệm như nhà tổ chức (Trip.com UK thừa nhận điều này) — tuyên bố "chúng tôi chỉ là đại lý" không phải lá chắn tuyệt đối.

### Cited Findings
**GetYourGuide (GYG)**
- Điều khoản nhà cung cấp mô tả GYG giao kết "Supplier-Customer Contract" thay mặt nhà cung cấp, **với tư cách commercial agent**; với khách thanh toán tại Mỹ, một pháp nhân khác (GetYourGuide Operations) thu tiền với tư cách **"limited payment agent"**, GYG là "Sub-Commercial Agent" — [GYG Supplier T&C V20261001 (PDF)](https://assets.contentstack.io/v3/assets/blt06f605a34f1194ff/blt4c47ea9f8441cda5/6a984529d05d4cf761582712/EXT._Supplier_T&C_V20261001.pdf); [GYG previous supplier terms](https://www.getyourguide.com/c/previous-supplier-terms-and-conditions/)
- Chính sách hủy mặc định cho khách: hủy **trước hơn 24 giờ** được hoàn toàn bộ "Booking Price"; hủy **trong vòng 24 giờ hoặc không đến (no-show)** không được hoàn — trừ khi mô tả tour, điều khoản nhà cung cấp hoặc voucher quy định khác — [GYG General Terms](https://www.getyourguide.com/c/general-terms-and-conditions/); [Odamitra so sánh GYG/Viator/Klook](https://odamitra.com/blog/getyourguide-viator-klook-cancellation-policies)
- Hoàn tiền về **phương thức thanh toán gốc** — [GYG General Terms](https://www.getyourguide.com/c/general-terms-and-conditions/)
- Trong "Free Cancellation Period", "GetYourGuide will give the Customer a Full Refund" — tức là sàn trực tiếp hoàn tiền (vì sàn cầm tiền) — [GYG Supplier T&C V20261001](https://assets.contentstack.io/v3/assets/blt06f605a34f1194ff/blt4c47ea9f8441cda5/6a984529d05d4cf761582712/EXT._Supplier_T&C_V20261001.pdf)
- GYG bán thêm gói "Cancellation Upgrade" qua đối tác bảo hiểm Companjon (một sản phẩm riêng có T&C riêng) — [Companjon x GYG T&C](https://cdn.getyourguide.com/tf/assets/static/checkout/companjon/Companjon_GetYourGuide_TermsAndConditions_EN_NAC_v1.pdf)

**Klook**
- "Each Klook activity has a different cancelation policy" — chính sách hủy theo từng sản phẩm — [Klook General Terms of Use](https://www.klook.com/conditions/)
- Giới hạn trách nhiệm kiểu nền tảng: "If you are dissatisfied with the Klook Platform… your sole and exclusive remedy against Klook is to discontinue use of the Klook Platform"; khách "relieve and hold Klook harmless from any and all liability arising from your use of any Third Party Website" — [Klook General Terms of Use](https://www.klook.com/conditions/)
- Khi nhà điều hành hủy sự kiện, điều khoản (theo trích dẫn trên diễn đàn) nói Klook "will process a full refund to the credit card you used to purchase such Voucher" — [Tripadvisor forum trích Klook terms](https://www.tripadvisor.com/ShowTopic-g1-i12290-k14607562-KLOOK_Did_not_refund_the_ticket_money-Bargain_Travel.html) (nguồn thứ cấp)
- Trang "Customer Promises": nếu merchant hủy, Klook "best efforts" lấy lại tiền hoặc dời lịch, nhưng quyết định cuối thuộc chính sách của merchant/operator — [Klook Customer Promises](https://www.klook.com/en-US/about/customer-promises/)
- Thuế phát sinh từ việc tích/sử dụng Klook Coupons là trách nhiệm của người tham gia — [BOC x Klook T&C](https://www.bochk.com/dam/boccreditcard/tbklook2026/Klook_TnC_EN.pdf)
- Gói sự kiện đặc biệt (vd. BTS Singapore) ghi rõ "shall not be eligible for cancellation, refund or change" — ví dụ sản phẩm "không hoàn hủy" phải ghi rõ tại trang sản phẩm — [Klook BTS T&C](https://res.klook.com/image/upload/BTS_WORLD_TOUR_ARIRANG_IN_SINGAPORE_-_General_Terms_and_Conditions_3_zwe4o3.pdf)

**Viator (Tripadvisor)**
- Viator có "Lowest Price Guarantee" cho "eligible matching offers": cùng tour, cùng nhà điều hành, cùng ngày; thời hạn khiếu nại các nguồn mâu thuẫn (48h sau khi tour bắt đầu vs 72h từ khi đặt); không cộng dồn với khuyến mãi Tripadvisor; quyết định hoàn "at the sole discretion of Tripadvisor" — [Viatravelers review 2026](https://viatravelers.com/viator-review/); [Tripadvisor support forum](https://www.tripadvisor.com/ShowTopic-g1-i12105-k10766686-o470-Viator_contact-Tripadvisor_Support.html) (nguồn thứ cấp, điều kiện mâu thuẫn)
- Chính sách hủy phổ biến trên Viator cũng là mốc 24h (theo bài so sánh) — [Odamitra](https://odamitra.com/blog/getyourguide-viator-klook-cancellation-policies)

**Trip.com / Ctrip**
- Trip.com cho đặt sản phẩm của nhà cung cấp bên thứ ba (vé máy bay, khách sạn, vé tham quan, ở một số nước có tour); điều khoản của nhà cung cấp áp dụng cho booking, nhưng **nếu mâu thuẫn thì điều khoản Trip.com ưu tiên**; khách tự chịu trách nhiệm mua bảo hiểm và giấy tờ — [Trip.com Terms](https://www.trip.com/contents/service-guideline/terms.html)
- Điều khoản gói du lịch (UK): Trip.com **chấp nhận trách nhiệm** về việc thực hiện dịch vụ trong gói theo quy định UK dù do bên thứ ba thực hiện, nhưng được giới hạn trách nhiệm theo các giới hạn trong hợp đồng của nhà cung cấp "in an identical manner as if such limitations applied directly to Trip" — [Trip.com Package Holiday Booking T&C](https://www.trip.com/trip-page/ptd-package-booking-conditions.html?locale=en-gb)

**Booking.com / mô hình chung**
- Booking.com chủ yếu theo mô hình agency (khách trả tại khách sạn), từ 2015 thêm "Payments by Booking" (merchant); ước tính ~50% doanh thu từ merchant — số liệu từ phân tích thứ cấp, không phải báo cáo chính thức — [AltexSoft: Merchant of Record in Travel](https://www.altexsoft.com/blog/merchant-of-record-in-travel/); [Mirai](https://www.mirai.com/blog/understanding-booking-coms-shift-to-the-merchant-model-and-a-roadmap-for-hotels-to-compete-with-it/)
- Expedia 10-K FY2025 định nghĩa: merchant model = Expedia là "merchant of record"; agency model = chuyển đặt chỗ cho nhà cung cấp — [Expedia 10-K FY2025](https://www.sec.gov/Archives/edgar/data/1324424/000132442426000008/expe-20251231.htm)

**Việt Nam**
- Vietravel (trang chính thức, khá cũ ~2020): khi khách hủy và muốn hoàn tiền, Vietravel đàm phán với nhà cung cấp **trong 15 ngày** và cam kết hoàn **tối đa 45 ngày**; khuyến khích "bảo lưu toàn bộ số tiền đã thanh toán" hoặc nhận voucher "Vietravel Gift"; nếu khách đã nhận ưu đãi/quà tặng thì có thể bị trừ lại khi hoàn — [Vietravel: Hướng dẫn chuyển/hoãn tour](https://www.vietravel.com/vn/tin-tuc-du-lich/huong-dan-thu-tuc-chuyen-hoac-hoan-tour-v13340.aspx)
- Biểu phí hủy gán cho Vietravel từ nguồn thứ ba (chưa xác minh): cọc 2.000.000đ không hoàn trước khi nộp visa, 3.000.000đ sau khi nộp visa; tour "giá sốc" không hoàn/không đổi, phí hủy 100% — [Vietnammoi](https://vietnammoi.vn/tham-khao-dieu-kien-huy-tour-du-lich-tai-cac-don-vi-lu-hanh-viet-nam-20200727160808704.htm); [Luật ACC](https://congtyluatacc.vn/huy-don-di-nuoc-ngoai-co-lay-lai-duoc-tien-da-dong-khong/)
- Luật Du lịch 2017: Điều 40 — kinh doanh đại lý lữ hành là "nhận bán chương trình du lịch của doanh nghiệp kinh doanh dịch vụ lữ hành cho khách du lịch để hưởng hoa hồng"; Điều 41 — hợp đồng đại lý lữ hành (phải có tên, địa chỉ bên giao và bên nhận đại lý…); Điều 42 — bên giao đại lý phải kiểm tra, giám sát và cung cấp thông tin chương trình cho đại lý; Điều 43 — trách nhiệm bên nhận đại lý — [Thư viện pháp luật](https://thuvienphapluat.vn/hoi-dap-phap-luat/muon-lam-dai-ly-du-lich-thi-co-can-dap-ung-dieu-kien-xin-giay-phep-gi-khong-138009380.html); [Luật Dương Gia](https://luatduonggia.vn/phap-luat/dai-ly-lu-hanh-la-gi-dieu-kien-de-kinh-doanh-dai-ly-lu-hanh/); [caselaw.vn – Luật Du lịch 2017](https://caselaw.vn/van-ban-phap-luat/314031-luat-du-lich-2017)

### Inferences
- Câu định vị phù hợp nhất cho Trip Xin Chào là mô hình GYG: "Trip Xin Chào hoạt động với tư cách **đại lý lữ hành** (Điều 40 Luật Du lịch 2017) bán chương trình du lịch của [tên DN lữ hành], đơn vị trực tiếp tổ chức và chịu trách nhiệm thực hiện tour" — ghi rõ tên, giấy phép lữ hành của nhà điều hành trên từng trang tour và trên xác nhận đặt chỗ. Cách này vừa khớp luật VN (đại lý hưởng hoa hồng), vừa giống ngôn ngữ "commercial agent" quốc tế.
- Nhưng nếu Trip Xin Chào **thu toàn bộ tiền** của khách (như sàn), thực tế khách và cơ quan quản lý sẽ coi Trip Xin Chào là người phải hoàn tiền trước (bài học CMA bên dưới). Nên ghi: "Nếu tour bị hủy bởi nhà điều hành, Trip Xin Chào hoàn 100% số tiền khách đã trả cho Trip Xin Chào trong X ngày, không phụ thuộc việc đã thu hồi được từ nhà điều hành" — rồi tự đòi lại nhà điều hành qua hợp đồng đại lý.
- Chính sách hủy: nên có **một mặc định đơn giản kiểu 24h/48h** cho tour ngày Sa Pa, và **bậc thang riêng** cho tour Vân Nam (do phụ thuộc thị thực/hộ chiếu/vé tàu), giống cách Vietravel có mốc "trước/sau nộp visa". Mỗi tour được ghi đè chính sách nhưng phải hiển thị rõ trước khi thanh toán (như GYG/Klook).
- Học Trip.com: điều khoản chung của Trip Xin Chào nên **ưu tiên hơn** điều khoản nhà điều hành khi mâu thuẫn, để khách không bị bất ngờ bởi điều khoản ẩn.
- Học Vietravel: cho khách lựa chọn bảo lưu/voucher **có giá trị cao hơn** (vd. 105–110%) thay vì hoàn tiền mặt, nhưng không ép buộc.

### Gaps
- Không đọc được nguyên văn: role statement của Viator, Klook (bản 2026), Airbnb Experiences, Booking.com, Traveloka, iVIVU, Mytour, Saigontourist, BestPrice — do chặn mạng và giới hạn số lượt tìm. Chưa có dữ liệu về luật áp dụng (governing law), giới hạn trách nhiệm bằng con số (cap), quy trình khiếu nại cụ thể của từng sàn.
- Không xác minh được biểu phí hủy hiện hành (2026) của Vietravel.
- Không có toàn văn Điều 41–43 Luật Du lịch 2017 (chỉ tóm tắt từ trang tư vấn luật).

## 2. Điều khoản đối tác/nhà cung cấp của Klook, GetYourGuide, Viator — và điều Trip Xin Chào nên đưa vào hợp đồng đại lý

### Takeaway
Các sàn lớn lấy hoa hồng ~20–30% giá bán lẻ, trả tiền **sau** khi tour diễn ra, cấm nhà cung cấp tự nhận hủy/giao dịch riêng với khách, giữ quyền dữ liệu đặt chỗ, thu phí khi nhà cung cấp tự hủy, và đòi **giá net thấp nhất (rate parity)**. Một đại lý nhỏ nên mirror: hoa hồng/giá net rõ ràng, thời điểm thanh toán, phí khi đối tác hủy, chống "cướp khách", quyền dùng ảnh, tiêu chuẩn chất lượng và bồi hoàn.

### Cited Findings
- **Hoa hồng GYG:** điều khoản quy định hoa hồng là % của retail price, ghi trong tài khoản từng nhà cung cấp; mức thường gặp 20–30%, nhà cung cấp mới thường bắt đầu ~30% (nguồn blog) — [GYG Supplier Terms](https://www.getyourguide.com/c/supplier-terms-and-conditions/); [Houseful Hospitality](https://housefulhospitality.com/getyourguide-commission/); [Basecamp Advertising](https://basecampadvertising.com/getyourguide-commission-rate/)
- **GYG báo trước 4 tuần** khi thay đổi hoa hồng (Mục 17.3, theo một hướng dẫn thứ cấp) — [automate.travel GYG supplier portal 2026](https://automate.travel/blog/getyourguide-supplier-portal-guide-2026/)
- **Cấm nhà cung cấp tự nhận hủy:** "Supplier will not directly accept cancellations of Bookings from Customers" — khách phải đi qua sàn — [GYG Supplier Terms](https://www.getyourguide.com/c/supplier-terms-and-conditions/)
- **Phạt nhà cung cấp tự hủy:** từ 1/11/2017, GYG vẫn thu hoa hồng trên booking bị nhà cung cấp hủy (trừ bất khả kháng) — [DestinationCTO 2017](https://www.destinationcto.com/2017/11/getyourguide-supplier-cancelled-bookings/); bản điều khoản cũ hơn quy định phí "twenty-five percent of the Retail Price of the Services for each affected Customer" khi nhà cung cấp hủy muộn — [GYG previous supplier terms](https://www.getyourguide.com/c/previous-supplier-terms-and-conditions/) (cần kiểm tra bản hiện hành); khách vẫn được hoàn 100% — [Regiondo](https://pro.regiondo.com/blog/getyourguide-supplier/)
- **Dữ liệu khách hàng (GYG):** GYG nắm dữ liệu nền tảng (booking, giao dịch) và "retains such data after termination"; với dữ liệu cá nhân "both GetYourGuide and Supplier act separately as Data Controllers"; nhà cung cấp phải tuân thủ luật bảo vệ dữ liệu và duy trì biện pháp bảo mật — [GYG Supplier Terms](https://www.getyourguide.com/c/supplier-terms-and-conditions/)
- **Viator:** nhà cung cấp đặt **net rate**, Viator/đối tác có "autonomy over the final Retail Price"; hoa hồng không công bố, thường 20–30% (phổ biến 25%); trả tiền sau ngày tour (hàng tuần PayPal hoặc hàng tháng chuyển khoản/Payoneer — nguồn mâu thuẫn); chương trình "Accelerate" cho phép tăng hoa hồng để được xếp hạng cao hơn — [Beacon Point: Viator Supplier Agreement 2026](https://beaconpointhq.com/tour-operator-marketing-resources/viator-supplier-agreement-retail-price-tour-operators/); [SambaHQ OTA commission rates 2026](https://www.sambahq.com/ota-supplier-guide/ota-commission-rates); [automate.travel Viator vs GYG](https://automate.travel/blog/viator-vs-getyourguide-for-operators/)
- **Rate parity Viator (bản cũ, nộp SEC 2023):** net rate của nhà cung cấp phải là "the lowest Net Rates offered by Supplier to any third party" — [SEC Exhibit 10.26](https://www.sec.gov/Archives/edgar/data/1933762/000182912623007166/amphitritedigital_ex10-26.htm)
- **Klook Merchant Portal Terms of Use (v1.2, 26/6/2021)** tồn tại dưới dạng PDF riêng cho merchant — [Klook Merchant Portal ToU](https://res.klook.com/image/upload/v1627442472/merchant/contract/Merchant_Portal_Terms_of_Use_v.1.2_JJC_26_Jun_2021.pdf) (chưa đọc được nội dung)
- **Luật VN:** bên giao đại lý (nhà điều hành) có nghĩa vụ kiểm tra, giám sát và cung cấp thông tin chương trình cho đại lý (Điều 42) — [Luật Dương Gia](https://luatduonggia.vn/phap-luat/dai-ly-lu-hanh-la-gi-dieu-kien-de-kinh-doanh-dai-ly-lu-hanh/)

### Inferences — khung điều khoản hợp đồng đại lý Trip Xin Chào nên có
1. **Giá & hoa hồng:** chọn một trong hai — (a) hoa hồng % trên giá bán lẻ niêm yết (kiểu GYG), hoặc (b) giá net + Trip Xin Chào tự định giá bán (kiểu Viator). Ghi rõ thông báo trước ≥ 4 tuần nếu thay đổi.
2. **Giá net tốt nhất / parity mềm:** đối tác không bán trực tiếp cho khách lẻ thấp hơn giá bán lẻ Trip Xin Chào niêm yết (parity với giá công khai, không đòi "thấp nhất mọi bên thứ ba" vì có thể vướng luật cạnh tranh — suy luận, chưa có nguồn VN).
3. **Không lôi kéo khách (non-circumvention):** đối tác không tự nhận hủy/đổi, không chào bán trực tiếp, không đưa số Zalo/WeChat cá nhân cho khách do Trip Xin Chào chuyển tới trong N tháng; vi phạm → trả hoa hồng gấp đôi trên booking bị lôi kéo. (Mô phỏng "Supplier will not directly accept cancellations".)
4. **Dữ liệu khách:** dữ liệu do Trip Xin Chào thu thập thuộc Trip Xin Chào; đối tác chỉ dùng để thực hiện tour; mỗi bên tự chịu trách nhiệm bảo vệ dữ liệu (theo mô hình "separate controllers" của GYG; tại VN cần đối chiếu Nghị định 13/2023 — chưa nghiên cứu).
5. **Đối tác hủy tour:** đối tác hoàn 100% cho khách qua Trip Xin Chào + vẫn trả hoa hồng/khoản phạt (vd. 25% giá bán lẻ, như bản cũ GYG), trừ bất khả kháng được định nghĩa rõ; đối tác chịu chi phí phát sinh thay thế.
6. **Thanh toán cho đối tác:** sau khi tour hoàn tất (vd. T+7 hoặc theo kỳ tháng), giữ lại khoản tranh chấp/khiếu nại chưa giải quyết.
7. **Nội dung/hình ảnh:** đối tác cấp quyền sử dụng không độc quyền, miễn phí ảnh/mô tả cho mục đích quảng bá; đối tác bảo đảm có quyền với ảnh và bồi hoàn nếu vi phạm bản quyền (thông lệ — chưa có trích dẫn nguyên văn từ sàn do không đọc được).
8. **Chất lượng & bảo hiểm:** đối tác phải có giấy phép lữ hành còn hiệu lực, HDV có thẻ, xe đủ điều kiện, mua bảo hiểm du lịch cho khách; Trip Xin Chào được quyền ngừng bán tour có đánh giá thấp/khiếu nại lặp lại (Điều 42 Luật Du lịch: bên giao đại lý phải cung cấp thông tin chính xác).
9. **Bồi hoàn (indemnity):** đối tác bồi hoàn cho Trip Xin Chào mọi thiệt hại, khiếu nại phát sinh từ việc thực hiện tour (tai nạn, ép mua sắm, đổi lịch trình).

### Gaps
- Không đọc được nguyên văn điều khoản non-circumvention, indemnity, content licence, quality score của cả ba sàn (domain bị chặn). File GYG V20261001 (hiệu lực 1/10/2026) đã được xác định nhưng không truy cập được.
- Klook: không tìm thấy mức hoa hồng nhà cung cấp chính thức; chỉ có affiliate (~5%, cookie 30 ngày theo [Referly](https://marketplace.referly.so/affiliate-programs/klook), nguồn thứ cấp).

## 3. Bài học mô hình kinh doanh: merchant vs agency, voucher/referral/affiliate, mở rộng mạng lưới đối tác

### Takeaway
Merchant-of-record (thu tiền trước) cho dòng tiền tốt, kiểm soát trải nghiệm và chính sách hoàn tiền, nhưng kéo theo trách nhiệm hoàn tiền, chargeback và nghĩa vụ thuế trên toàn bộ doanh thu; agency (khách trả nhà cung cấp) nhẹ rủi ro nhưng mất kiểm soát. Các sàn kiểm soát lạm dụng khuyến mãi/giới thiệu bằng điều khoản cấm tự giới thiệu, cấm đa tài khoản, quyền hủy coupon nghi gian lận, và quyền sửa/chấm dứt chương trình bất kỳ lúc nào.

### Cited Findings
- Merchant model: OTA là merchant of record, chịu luồng thanh toán; Booking.com bổ sung merchant (Payments by Booking) từ 2015 bên cạnh agency — [AltexSoft](https://www.altexsoft.com/blog/merchant-of-record-in-travel/); [WEX: Merchant vs agency](https://www.wexinc.com/resources/blog/merchant-vs-agency-model-travel-payments/)
- Tranh luận: phân khúc "merchant" của Booking không hoàn toàn giống merchant model truyền thống vì Booking "explicitly does not" ôm tồn kho — [Monetary Musings](https://blog.thesharmas.org/2020/05/01/booking-holdings-bkng-deep-dive/) (quan điểm cá nhân)
- **Klook referral/coupon:** cấm quảng bá link giới thiệu của chính mình; tạo nhiều tài khoản hoặc gửi lời mời tới địa chỉ khác để lách có thể bị **mất tư cách thành viên và coupon**; Klook có quyền hủy referral/coupon nghi gian lận; có quyền thay đổi/chấm dứt chương trình bất kỳ lúc nào — [Klook General Terms of Use](https://www.klook.com/conditions/) (trang có thể là bản cũ)
- Cơ chế thưởng Klook: người được giới thiệu giảm $5 cho hoạt động đầu tiên, người giới thiệu nhận $5 **sau khi booking được hoàn tất (completed)** — [Klook blog US](https://www.klook.com/en-US/blog/invite-friends-get-free-credit/)
- Klook affiliate: ~5% hoa hồng, cookie 30 ngày (nguồn thứ cấp) — [Referly](https://marketplace.referly.so/affiliate-programs/klook)
- Viator Lowest Price Guarantee không cộng dồn với khuyến mãi khác; quyết định theo "sole discretion" — [Tripadvisor forum](https://www.tripadvisor.com/ShowTopic-g1-i12105-k10766686-o470-Viator_contact-Tripadvisor_Support.html)
- Vietravel: khi hoàn tiền, trừ lại giá trị ưu đãi/quà tặng đã nhận — chống lạm dụng "đặt để lấy quà rồi hủy" — [Vietravel](https://www.vietravel.com/vn/tin-tuc-du-lich/huong-dan-thu-tuc-chuyen-hoac-hoan-tour-v13340.aspx)
- Viator xếp hạng có ảnh hưởng của hoa hồng (Accelerate) — mô hình "trả thêm để hiển thị" — [SambaHQ](https://www.sambahq.com/ota-supplier-guide/ota-commission-rates)

### Inferences
- Với Trip Xin Chào (nhỏ, bán tour đối tác): **mô hình lai** — thu cọc (vd. 20–30%, đủ phủ hoa hồng) qua Trip Xin Chào, phần còn lại trả trực tiếp cho nhà điều hành hoặc thu đủ rồi chuyển sau tour. Thu cọc = hoa hồng giúp: dòng tiền đủ, giảm rủi ro hoàn tiền số lớn, giảm doanh thu tính thuế nếu hóa đơn tách (cần tư vấn kế toán — chưa nghiên cứu thuế VN).
- Chương trình CTV/giới thiệu: (1) thưởng chỉ trả **sau khi tour hoàn thành** và hết hạn hủy; (2) cấm tự giới thiệu/đặt cho chính mình, cấm đa tài khoản/cùng SĐT/cùng số CCCD; (3) quyền thu hồi (clawback) nếu booking bị hủy/hoàn/chargeback; (4) trần thưởng mỗi tháng; (5) quyền sửa/chấm dứt chương trình; (6) cấm chạy quảng cáo tranh từ khóa thương hiệu (thông lệ affiliate — chưa có nguồn trích dẫn).
- Voucher/mã giảm: không cộng dồn; một mã/booking; không quy đổi tiền mặt; hoàn tiền thì trừ giá trị ưu đãi; quyền hủy mã nghi gian lận.
- Mở rộng mạng lưới đối tác: checklist onboarding (giấy phép lữ hành, bảo hiểm, HDV có thẻ, lịch trình bằng văn bản có điểm mua sắm công khai), chấm điểm theo đánh giá/khiếu nại/tỷ lệ đối tác hủy, và quyền tạm ngừng bán.

### Gaps
- Không tìm được tài liệu chính thức (Skift/PhocusWire) giải thích vì sao các sàn tour chuyển sang "pay now" vs "pay at operator"; không có số liệu chargeback.
- Không có dữ liệu cách Klook/GYG chấm điểm đối tác (quality score) — tìm kiếm không trả kết quả.
- Chưa nghiên cứu khía cạnh thuế (VAT/hóa đơn hoa hồng đại lý) tại VN.

## 4. Thất bại/tranh cãi đã biết và điều khoản lẽ ra ngăn được thiệt hại

### Takeaway
Bốn bài học chính: (1) doanh nghiệp chịu trách nhiệm về thông tin chatbot/AI trên web của mình (Air Canada 2024); (2) khi đã thu tiền, cơ quan quản lý buộc người bán hoàn tiền nhanh (14 ngày EU/UK) dù chưa đòi được nhà cung cấp, và voucher thay tiền mặt cần khách đồng ý; (3) "tour 0 đồng"/ép mua sắm bị luật Trung Quốc (Điều 35 Luật Du lịch) phạt nặng — đây là rủi ro trực tiếp cho tour Vân Nam; (4) đánh giá giả bị phạt nặng (FTC) và chiếm ~8% bài gửi lên Tripadvisor.

### Cited Findings
**Air Canada chatbot (Moffatt v. Air Canada, 2024 BCCRT 149, quyết định 14/2/2024)**
- Chatbot trên web gợi ý khách có thể xin giá vé tang lễ (bereavement fare) **hồi tố**; chính sách thật không cho phép. Air Canada lập luận chatbot là "a separate legal entity responsible for its own actions" — tòa bác bỏ, kết luận **negligent misrepresentation**; bồi thường 650,88 CAD + lãi + phí — [ABA Business Law Today](https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/); [Quyết định CRT](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do); [McCarthy Tétrault](https://www.mccarthy.ca/en/insights/blogs/techlex/moffatt-v-air-canada-misrepresentation-ai-chatbot)
- Bình luận: hãng không có tuyên bố từ chối về độ chính xác của chatbot hay nhấn mạnh chính sách văn bản là căn cứ — yếu tố khiến khách thắng — [McMillan](https://mcmillan.ca/insights/a-word-of-caution-company-liable-for-misrepresentations-made-by-chatbot/)

**Hoàn tiền thời COVID**
- CMA (UK): gói du lịch bị hủy phải hoàn **trong 14 ngày** theo Package Travel Regulations; đại lý trực tuyến "legally bound to refund… regardless of whether or not the agent has received money back from suppliers"; Tòa án tối cao tuyên Teletext Holidays và Alpharooms.com vi phạm; loveholidays cam kết hoàn hơn 18 triệu bảng — [CMA case page](https://www.gov.uk/cma-cases/covid-19-cancellations-package-holidays); [CMA press release loveholidays](https://www.gov.uk/government/news/loveholidays-to-refund-over-18-million-for-cancelled-holidays)
- EU: nhà tổ chức gói phải hoàn trong 14 ngày; voucher thay tiền "always requires the passenger's or traveller's agreement"; với trung gian thì "no general reply can be given" — [European Commission FAQ](https://commission.europa.eu/strategy-and-policy/coronavirus-response/travel-during-coronavirus-pandemic/travel-during-pandemic-faq_en?prefLang=cs)
- Which? ghi nhận một số đại lý thu phí hành chính khi xử lý hoàn vé — [Which?](https://www.which.co.uk/news/article/travel-agents-charging-to-process-coronavirus-flight-refunds-anuTL2b2VHi0); CMS: điều khoản về voucher thay thế "need to be carefully thought through in advance" — [CMS Law](https://cms.law/en/gbr/legal-updates/recent-lessons-on-refusing-refunds-in-the-travel-sector)

**"Tour 0 đồng" / ép mua sắm (Trung Quốc – Việt Nam)**
- 《旅游法》第三十五条: "旅行社不得以不合理的低价组织旅游活动，诱骗旅游者，并通过安排购物或者另行付费旅游项目获取回扣等不正当利益"; không được chỉ định điểm mua sắm/dịch vụ tự trả phí, trừ khi hai bên thỏa thuận hoặc khách yêu cầu và không ảnh hưởng khách khác; khách có quyền yêu cầu trả hàng và hoàn tiền trong **30 ngày** sau chuyến đi — [MCT doc](https://www.mct.gov.cn/whzx/whyw/201809/W020180928369349220568.doc); [Xiamen WLJ PDF](https://wlj.xm.gov.cn/zwgk/91301/202406/P020240628631691887089.pdf)
- Điều 98: phạt 3–30 vạn NDT, đình chỉ kinh doanh, có thể thu hồi giấy phép, xử lý HDV — cùng nguồn trên
- Án lệ: Chi nhánh Trùng Khánh của China Travel Service Head Office bị phạt 300.000 NDT + đình chỉ 2 tháng (hợp đồng "âm dương", giá thấp, chỉ định điểm mua sắm); một công ty ở Hạ Môn phạt 300.000 NDT; tháng 7/2026 một công ty ở Trịnh Châu bị phạt 30.000 NDT + đình chỉ 7 ngày vì tự ý đưa khách vào nhiều điểm mua sắm — [gov.cn 2026/07](https://www.gov.cn/hudong/202607/content_7076451.htm); [MCT doc](https://www.mct.gov.cn/whzx/whyw/201809/W020180928369349220568.doc)
- Việt Nam: VnExpress có chuyên đề "Khách Trung Quốc với tour 0 đồng"; một cửa hàng ở phường Hà Khẩu (TP Lào Cai) chỉ bán cho khách Trung Quốc từng bị phạt 500 triệu đồng; một công ty đón khách TQ không có HDV bị phạt 25 triệu và tước giấy phép 12 tháng — [VnExpress topic](https://vnexpress.net/topic/khach-trung-quoc-voi-tour-0-dong-21848); [Dân trí 2017](https://dantri.com.vn/du-lich/cua-hang-chi-ban-cho-khach-trung-quoc-nhuc-nhoi-nhung-khong-de-giai-quyet-20170706071632348.htm); khách không mua sắm bị HDV đuổi xuống xe — [Lao động xã hội](https://laodongxahoi.tcnnld.vn/pages/detail/28002/Di-du-lich-khong-mua-sam-hanh-khach-bi-huong-dan-vien-duoi-xuong-xe.html)

**Đánh giá giả**
- Tripadvisor 2025 Transparency Report (dữ liệu 2024): 2,7 triệu đánh giá gian lận / 31,1 triệu bài gửi (~8%); "review boosting" do chủ DN/nhân viên tự đăng chiếm 54% gian lận; 214.000 đánh giá do AI viết bị gỡ — [Tripadvisor mediaroom](https://tripadvisor.mediaroom.com/2025-03-18-TripAdvisors-2025-Transparency-Report-reveals-strong-review-submissions-and-improved-fraud-detection); [CNBC qua NBC](https://www.nbcnewyork.com/news/business/money-report/heres-how-many-fake-reviews-tripadvisor-found-on-its-website-in-2024/6277840/)
- FTC (Mỹ) quy tắc cấm đánh giá giả, hiệu lực 21/10/2024, phạt dân sự tới $51.744/vi phạm (điều chỉnh lạm phát ~$53.088 năm 2025), bao gồm đánh giá do AI tạo — [FTC press release](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials); [FTC 2025 warning template](https://search.ftc.gov/system/files/ftc_gov/pdf/2025-Fake-Review-Warning-Template.pdf)

### Inferences — điều khoản ngăn thiệt hại cho Trip Xin Chào
- **AI/chatbot (Zalo bot, chat web):** (a) chatbot chỉ trả lời từ chính sách đã công bố, dẫn link; (b) điều khoản: "Thông tin chính thức về giá, hủy, hoàn là nội dung tại trang Chính sách và Xác nhận đặt chỗ"; (c) nhưng **không dựa vào disclaimer để chối** — Air Canada cho thấy tòa vẫn có thể buộc trách nhiệm; nên cam kết "nếu nhân viên/chatbot của chúng tôi thông tin sai gây thiệt hại, chúng tôi sẽ xử lý theo mức có lợi cho khách trong phạm vi chênh lệch" — rẻ hơn kiện tụng và tạo uy tín.
- **Hoàn tiền:** cam kết thời hạn hoàn cụ thể (vd. 7–14 ngày làm việc), không phụ thuộc việc nhà điều hành đã trả lại chưa; voucher/bảo lưu chỉ là lựa chọn có sự đồng ý của khách; không thu phí xử lý hoàn khi lỗi do nhà điều hành/bất khả kháng.
- **Tour Vân Nam (chống tour 0 đồng):** (a) cam kết công khai "**không ép mua sắm**"; lịch trình ghi rõ mọi điểm mua sắm (nếu có) và thời lượng; khách có quyền từ chối; (b) hợp đồng với đối tác Trung Quốc/VN: cấm điểm mua sắm ngoài lịch trình, cấm thu thêm tự phí không thỏa thuận, phạt + bồi hoàn cho khách, Trip Xin Chào được quyền chấm dứt hợp đồng; (c) dẫn chiếu quyền 30 ngày trả hàng/hoàn tiền theo Điều 35 Luật Du lịch TQ; (d) không bán tour giá thấp bất thường (dưới chi phí).
- **Đánh giá:** chỉ khách đã đi tour mới đánh giá (verified booking); cấm đối tác/nhân viên tự đánh giá; không trả thưởng đổi đánh giá tốt (có thể khuyến khích đánh giá nói chung nhưng không điều kiện hóa nội dung); quyền gỡ đánh giá vi phạm nhưng **không gỡ đánh giá tiêu cực thật**.

### Gaps
- Chưa tìm được vụ xử phạt cụ thể về ép mua sắm trên tuyến Lào Cai – Hà Khẩu – Vân Nam (chỉ có tin chung).
- Chưa có vụ việc lạm dụng voucher/referral cụ thể được báo chí nêu tên trong ngành tour.
- Chưa đối chiếu luật VN về bảo vệ người tiêu dùng (Luật BVQLNTD 2023) và xử phạt hành chính du lịch hiện hành — nên giao nghiên cứu riêng.
