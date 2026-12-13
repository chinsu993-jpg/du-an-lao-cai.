# Bảo vệ dữ liệu cá nhân & tiếp thị điện tử tại Việt Nam — áp dụng cho Trip Xin Chào (tripxinchao.com)

> Ghi chú phương pháp (đọc trước): Phiên nghiên cứu ngày 13/12/2026. Công cụ WebFetch bị chặn với thuvienphapluat.vn, tilleke.com, vietnam-briefing.com (lỗi mạng của phiên, không phải nguồn không tồn tại). Mọi dữ kiện dưới đây lấy từ trích đoạn kết quả tìm kiếm (snippet) của các nguồn được dẫn; CHƯA đối chiếu nguyên văn từng điều. Những điểm đánh dấu **[CHƯA XÁC MINH]** là từ hiểu biết nền hoặc nguồn mâu thuẫn — cần luật sư/người soạn đối chiếu văn bản gốc trên Công báo (congbaocdn.chinhphu.vn) hoặc thuvienphapluat.vn trước khi đưa vào chính sách.

## 1. Khung pháp lý hiện hành (tháng 12/2026): Luật 91/2025/QH15, Nghị định 356/2025, số phận Nghị định 13/2023, chế tài

### Takeaway
Khung hiện hành gồm: Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 (thông qua 26/6/2025, hiệu lực 01/01/2026) + Nghị định 356/2025/NĐ-CP (ban hành 31/12/2025, hiệu lực 01/01/2026, thay thế Nghị định 13/2023/NĐ-CP) + Nghị định 330/2026/NĐ-CP về xử phạt hành chính (ngày 19/8/2026). Mức phạt trần: 10 lần khoản thu (mua bán dữ liệu), 5% doanh thu năm trước (vi phạm chuyển dữ liệu xuyên biên giới), 3 tỷ đồng cho vi phạm khác (tổ chức; cá nhân = 1/2).

### Cited Findings
- Luật 91/2025/QH15 được Quốc hội thông qua ngày 26/6/2025, gồm 5 chương 39 điều; định nghĩa dữ liệu cá nhân là dữ liệu số hoặc thông tin dạng khác xác định/giúp xác định một con người cụ thể — [thuvienphapluat.vn – Law 91/2025/QH15](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Law-91-2025-QH15-Personal-Data-Protection-665440.aspx); văn bản chính thức đăng Công báo số 971+972 ngày 24/7/2025 — [Công báo Chính phủ (PDF)](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf)
- Luật có hiệu lực từ 01/01/2026 — [VCCI](https://www.vcci.com.vn/tin-tuc/luat-bao-ve-du-lieu-ca-nhan-luu-y-ve-hanh-lang-phap-ly-moi-cho-doanh-nghiep); [LuatVietnam](https://luatvietnam.vn/legal-updates/the-latest-law-on-personal-data-protection-and-the-guiding-documents-892-106778-article.html)
- Nghị định 356/2025/NĐ-CP ngày 31/12/2025 quy định chi tiết Luật, có hiệu lực 01/01/2026, thay thế Nghị định 13/2023/NĐ-CP — [Thư viện Pháp luật – NĐ 356/2025](https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx); [EY Legal Alert 3/2026](https://www.ey.com/en_vn/technical/tax/tax-and-law-updates/legal-alert-march-2026-decree-no-356-2025-nd-cp-providing-detailed-guidance-for-implementation-of-personal-data-protection-law); [PwC 28/01/2026](https://www.pwc.com/vn/vn/publications/legal-news-brief/20260128-new-rules-personal-data-protection.html); [VILAF](https://www.vilaf.com.vn/blog/vietnams-new-personal-data-protection-decree-key-compliance-requirements-effective-immediately/). Một nguồn nói NĐ 356 có 5 chương 42 điều — số điều chưa thống nhất giữa các nguồn.
- Chuyển tiếp (Điều 39 Luật, theo Rouse): hoạt động xử lý đang thực hiện theo NĐ 13 được tiếp tục mà không phải xin lại sự đồng ý; hồ sơ đánh giá tác động đã nộp trước 01/01/2026 vẫn có giá trị, nhưng mọi cập nhật sau ngày đó phải theo Luật mới và NĐ 356 — [Rouse](https://rouse.com/insights/news/2025/vietnam-s-new-personal-data-protection-law-what-businesses-need-to-know); [China Briefing/Dezan Shira](https://www.china-briefing.com/china-outbound-news/vietnam-personal-data-protection-regulation-decree-356)
- Chế tài trong Luật (Điều 8 theo các nguồn): phạt tối đa đối với mua bán dữ liệu cá nhân = 10 lần khoản thu có được từ vi phạm; vi phạm chuyển dữ liệu xuyên biên giới = tối đa 5% doanh thu năm trước liền kề của tổ chức; nếu không có doanh thu hoặc tính theo doanh thu thấp hơn mức cố định thì áp dụng mức trần cố định (3 tỷ đồng) — [LSVN](https://lsvn.vn/mua-ban-du-lieu-ca-nhan-trai-phep-co-the-bi-phat-toi-10-lan-doanh-thu-a160473.html); [Viettimes](https://viettimes.vn/phat-den-3-ty-dong-doi-voi-hanh-vi-mua-ban-du-lieu-ca-nhan-trai-phep-post186927.html); [Tilleke & Gibbins](https://tilleke.com/insights/vietnams-new-personal-data-protection-law-a-closer-look)
- EY lưu ý: chưa rõ "doanh thu" là doanh thu tại Việt Nam hay toàn cầu — [EY Legal Alert 7/2025 (VN)](https://www.ey.com/content/dam/ey-unified-site/ey-com/vi-vn/technical/tax/documents/legal-alert-july-2025-personal-data-protection-law-vn.pdf)
- Nghị định 330/2026/NĐ-CP ngày 19/8/2026 quy định xử phạt vi phạm hành chính trong lĩnh vực an ninh mạng và bảo vệ dữ liệu cá nhân; các nguồn ghi hiệu lực từ 19/8/2026; mức phạt tối đa cho "vi phạm khác" về BVDLCN là 3 tỷ đồng; mức phạt quy định cho tổ chức, cá nhân bằng 1/2; mua bán trái phép dữ liệu: 2–10 lần khoản thu — [LuatVietnam](https://luatvietnam.vn/tin-van-ban-moi/nghi-dinh-330-2026-vi-pham-ve-bao-ve-du-lieu-ca-nhan-co-the-bi-phat-den-3-ty-dong-186-111871-article.html); [Luật Việt An](https://luatvietan.vn/nghi-dinh-330-2026-nd-cp.html); [VTV](https://vtv.vn/muc-xu-phat-vi-pham-hanh-chinh-doi-voi-hanh-vi-vi-pham-ve-bao-ve-du-lieu-ca-nhan-100260822173738942.htm); [EY – Decree 330](https://www.ey.com/content/dam/ey-unified-site/ey-com/vi-vn/technical/tax/documents/ey-vn-decree-330-providing-sanctions-for-personal-data-protection.pdf)
- Các khung phạt cụ thể được báo chí nêu (chưa đối chiếu điều khoản): 30–50 triệu và 50–70 triệu đồng cho một số vi phạm về sự đồng ý; 20–40 triệu, 40–60 triệu cho các vi phạm khác (vd. cản trở hoạt động BVDLCN) — [LuatVietnam](https://luatvietnam.vn/tin-van-ban-moi/nghi-dinh-330-2026-vi-pham-ve-bao-ve-du-lieu-ca-nhan-co-the-bi-phat-den-3-ty-dong-186-111871-article.html); [Baotintuc](https://baotintuc.vn/thoi-su/muc-xu-phat-vi-pham-hanh-chinh-doi-voi-hanh-vi-vi-pham-ve-bao-ve-du-lieu-ca-nhan-20260822175205827.htm)
- Có một kết quả nhắc "Nghị định 363/2026/NĐ-CP" xử phạt trong lĩnh vực *dữ liệu* (Luật Dữ liệu), mức tối đa cá nhân 100 triệu đồng — khác với NĐ 330 — [lawplayer](https://lawplayer.com/vn/act/vn-congbao-470550)

### Inferences
- Với Trip Xin Chào, rủi ro tài chính lớn nhất là hạng mục "chuyển dữ liệu xuyên biên giới" (VPS Malaysia, Brevo EU, AI Mỹ) vì trần phạt tính theo % doanh thu; và "chia sẻ/bán dữ liệu" cho đối tác nếu bị coi là mua bán dữ liệu (ví dụ nhận hoa hồng/phí theo lead).
- NĐ 13/2023 đã hết hiệu lực; mọi tài liệu mẫu/chính sách mạng còn dẫn "Nghị định 13" cần được viết lại theo Luật 91 + NĐ 356.

### Gaps
- Chưa đọc nguyên văn Điều 8 Luật 91 và các điều của NĐ 330 tương ứng từng hành vi (thiếu chính sách, không có đồng ý, không trả lời yêu cầu…).
- Ngày hiệu lực chính xác của NĐ 330/2026 (một số nguồn ghi 19/8/2026 vừa là ngày ký vừa là ngày hiệu lực) — cần kiểm tra điều khoản thi hành.
- Quan hệ giữa NĐ 330 (BVDLCN) và NĐ 363/2026 (lĩnh vực dữ liệu) chưa làm rõ.

## 2. Sự đồng ý, rút lại đồng ý, quyền chủ thể dữ liệu & thời hạn phản hồi, nội dung thông báo, lưu hồ sơ

### Takeaway
Sự đồng ý phải kiểm chứng được (ai, khi nào, đồng ý cái gì) và phải được lưu giữ; cấm cơ chế mặc định đồng ý và hướng dẫn gây nhầm lẫn. Dùng dữ liệu để tiếp thị/quảng cáo đòi hỏi sự đồng ý riêng, khách hàng phải biết nội dung, hình thức, tần suất và có cơ chế từ chối. NĐ 356 thay mốc chung 72 giờ của NĐ 13 bằng thời hạn chi tiết: phản hồi 2 ngày làm việc; thực hiện 10–20 ngày tùy loại yêu cầu.

### Cited Findings
- Phương thức đồng ý phải cho phép xác minh ai đồng ý, thời điểm, nội dung đồng ý; bên kiểm soát phải lưu bằng chứng đồng ý; cấm cơ chế đồng ý mặc định và hướng dẫn không rõ ràng/gây nhầm lẫn giữa đồng ý và không đồng ý — [VNETWORK tóm tắt NĐ 356](https://www.vnetwork.vn/en-US/news/nghi-dinh-356-2025-nd-cp/); [LuatVietnam – điểm mới NĐ 356 so với NĐ 13](https://english.luatvietnam.vn/legal-updates/new-features-of-decree-356-2025-compared-with-decree-13-2023-on-personal-data-protection-892-106712-article.html); [Indochine Counsel](https://indochinecounsel.com/special-alert-decree-no-356-2025-a-new-protective-shield-for-personal-data-in-vietnam)
- Yêu cầu truy cập/chỉnh sửa/cung cấp dữ liệu: phản hồi trong 2 ngày làm việc; thực hiện trong 10 ngày (15 ngày nếu liên quan bên thứ ba), được gia hạn một lần. Yêu cầu rút lại đồng ý/hạn chế/phản đối xử lý: phản hồi 2 ngày làm việc; thực hiện trong 15 ngày (20 ngày nếu liên quan bên thứ ba). NĐ 13 trước đây chỉ có mốc chung 72 giờ — [Lexology – Key developments under Decree 356](https://www.lexology.com/library/detail.aspx?g=df325cea-156f-4291-aa29-275d88314f30); [Rouse 2026](https://rouse.com/insights/news/2026/vietnam-key-developments-in-personal-data-protection-under-decree-no-356-2025-nd-cp-and-issues-businesses-need-to-review)
- Điều 28 Luật 91 (BVDLCN trong kinh doanh dịch vụ quảng cáo): doanh nghiệp chỉ được dùng dữ liệu khách hàng do bên kiểm soát chuyển giao theo thỏa thuận hoặc tự thu thập qua hoạt động kinh doanh; xử lý dữ liệu để tiếp thị phải có sự đồng ý, khách hàng biết rõ nội dung, hình thức, tần suất quảng cáo; quảng cáo theo hành vi/cá nhân hóa chỉ khi khách đồng ý cho theo dõi; phải có cơ chế để khách từ chối/ngừng nhận quảng cáo; doanh nghiệp phải chứng minh việc sử dụng là hợp pháp — [Công báo – Luật 91](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf); [VOH](https://voh.com.vn/phap-luat/co-duoc-su-dung-du-lieu-khach-hang-de-quang-cao-tiep-thi-lai-khong-645977.html); [Bộ Công an – BVDLCN trong một số hoạt động](https://mps.gov.vn/chinh-sach-phap-luat/bai-viet/bao-ve-du-lieu-ca-nhan-trong-mot-so-hoat-dong-1754989261)
- Khi xử lý dữ liệu nhạy cảm, chủ thể phải được thông báo trước khi đồng ý rằng dữ liệu đó thuộc loại nhạy cảm — [Công báo – Luật 91](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf) (theo trích đoạn tìm kiếm)
- NĐ 356 ban hành bộ biểu mẫu mới, toàn diện hơn để ghi nhận hoạt động xử lý (thay biểu mẫu NĐ 13); hồ sơ phải rà soát, cập nhật 6 tháng/lần kể từ lần nộp đầu nếu có mục đích mới hoặc thay đổi bên kiểm soát/bên xử lý/bên thứ ba — [Lexology – The Next Chapter](https://www.lexology.com/library/detail.aspx?g=837aa7c2-e310-48ee-ada8-b2fa2a71931b); [EuroCloud](https://eurocloud.org/news/decree-356-2025-nd-cp-the-next-chapter-in-vietnam-s-personal-data-protection-framework)

### Inferences
- Thiết kế form/landing page lead-magnet: (1) checkbox KHÔNG tích sẵn cho "nhận PDF + 8 email chăm sóc + mã giảm 10%" (mục đích tiếp thị) tách riêng khỏi checkbox/xác nhận "đã đọc chính sách" và khỏi xử lý để tư vấn tour; (2) nêu rõ nội dung, hình thức (email, Zalo), tần suất (8 email trong X ngày) — vì Điều 28 yêu cầu khách biết "nội dung, hình thức, tần suất"; (3) lưu log đồng ý: timestamp, IP/user-agent, phiên bản văn bản thông báo, nguồn form, checkbox nào được tích; (4) link hủy đăng ký trong mọi email và cơ chế rút lại trên Zalo.
- Quy trình nội bộ phải có SLA: xác nhận yêu cầu trong 2 ngày làm việc; hoàn tất trong 10/15/20 ngày; khi khách rút đồng ý phải lan truyền tới Brevo và đối tác (vì "liên quan bên thứ ba" kéo thời hạn lên 15/20 ngày — nghĩa là luật dự liệu việc phải thông báo cho bên thứ ba).
- Không được "mua" lời đồng ý tiếp thị bằng điều kiện bắt buộc để nhận PDF nếu điều đó bị coi là ép buộc — [CHƯA XÁC MINH] chưa tìm thấy quy định cụ thể về "đồng ý có điều kiện"; nên để đồng ý tiếp thị là lựa chọn riêng hoặc ghi rõ PDF gửi kèm chuỗi email và cho phép hủy bất kỳ lúc nào.

### Gaps
- Chưa có nguyên văn danh sách nội dung bắt buộc của "thông báo xử lý dữ liệu" theo Luật 91/NĐ 356 (mục đích, loại dữ liệu, bên nhận, thời gian lưu, quyền, hậu quả…). [CHƯA XÁC MINH] theo khung NĐ 13 trước đây gồm: mục đích; loại dữ liệu; cách thức xử lý; tổ chức/cá nhân liên quan; hậu quả/thiệt hại không mong muốn; thời gian bắt đầu/kết thúc xử lý — cần đối chiếu điều tương ứng của Luật 91.
- Chưa xác định căn cứ xử lý không cần đồng ý (thực hiện hợp đồng — ví dụ dữ liệu cần để đặt tour) theo nguyên văn Luật 91.
- Thời hạn lưu bằng chứng đồng ý chưa tìm thấy.

## 3. Dữ liệu nhạy cảm (hộ chiếu/CCCD, vị trí) và trẻ em

### Takeaway
Danh mục dữ liệu nhạy cảm do Chính phủ ban hành (trong NĐ 356). Các nguồn liệt kê: nguồn gốc chủng tộc/dân tộc, quan điểm chính trị, tôn giáo, đời sống riêng tư, sức khỏe, sinh trắc học, di truyền, dữ liệu vi phạm pháp luật; dữ liệu vị trí và sinh trắc học có chế độ thông báo sự cố riêng (72 giờ). Chưa xác nhận được số hộ chiếu/CCCD có thuộc danh mục nhạy cảm hay không. Quy định trẻ em chưa xác minh được trong phiên này.

### Cited Findings
- Dữ liệu nhạy cảm được định nghĩa là dữ liệu gắn với quyền riêng tư; danh mục cụ thể do Chính phủ ban hành — [Công báo – Luật 91](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf)
- Danh mục theo các bài phân tích NĐ 356: chủng tộc, dân tộc, quan điểm chính trị, tôn giáo, đời sống riêng tư, sức khỏe, sinh trắc học, di truyền; bổ sung dữ liệu vi phạm pháp luật của cá nhân; bỏ "dữ liệu phản ánh lịch sử hoạt động trên không gian mạng" khỏi danh mục nhạy cảm — [CDLAF](https://cdlaf.vn/quy-dinh-lien-quan-den-du-lieu-ca-nhan-theo-phap-luat-bao-ve-du-lieu-ca-nhan-hien-hanh/); [Wiki Legal](https://wikilegal.vn/nghi-dinh-356-2025-nd-cp-diem-moi-ve-bao-ve-du-lieu-ca-nhan/)
- Sự cố liên quan dữ liệu vị trí và sinh trắc học: bên kiểm soát phải thông báo chủ thể bị ảnh hưởng trong ≤72 giờ kể từ khi phát hiện và báo cáo cơ quan có thẩm quyền; lưu hồ sơ sự cố tối thiểu 5 năm sau khắc phục — [Thư viện Pháp luật – NĐ 356](https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx); [nhimg.org guide](https://nhimg.org/vietnam-personal-data-protection-guide)

### Inferences
- Bản chụp hộ chiếu/CCCD chứa ảnh chân dung (có thể bị coi là dữ liệu sinh trắc học nếu dùng để nhận dạng) và thông tin quốc tịch/dân tộc (CCCD có trường "dân tộc", "tôn giáo" ở thẻ cũ) → nên xử lý NHƯ dữ liệu nhạy cảm: thông báo rõ là nhạy cảm trước khi đồng ý, thu riêng chỉ cho tour Vân Nam, mã hóa, giới hạn người truy cập, xóa ngay sau khi tour kết thúc/hồ sơ visa xong.
- Việc trực tiếp xử lý dữ liệu nhạy cảm có thể làm Trip Xin Chào MẤT quyền miễn trừ dành cho doanh nghiệp nhỏ (xem mục 7) — đây là pitfall lớn nhất của tour Trung Quốc. Phương án giảm rủi ro: để đối tác lữ hành quốc tế trực tiếp thu bản chụp hộ chiếu (khách gửi thẳng cho đối tác), Trip Xin Chào không lưu.
- Không thu dữ liệu vị trí chính xác (GPS) qua web/chat trừ khi thật cần.

### Gaps
- Chưa xác nhận số CCCD/hộ chiếu có trong danh mục nhạy cảm của NĐ 356 hay không.
- Trẻ em: [CHƯA XÁC MINH] NĐ 13 (cũ) yêu cầu đồng ý của trẻ từ đủ 7 tuổi và của cha mẹ/người giám hộ; chưa tìm được điều tương ứng trong Luật 91/NĐ 356. Áp dụng thực tế: thu dữ liệu trẻ đi tour qua người lớn đặt tour, ghi nhận đồng ý của cha mẹ/người giám hộ.

## 4. Chuyển dữ liệu xuyên biên giới (VPS Malaysia, Brevo EU, AI Mỹ): hồ sơ đánh giá tác động, miễn trừ, thời hạn

### Takeaway
Lưu dữ liệu thu thập tại Việt Nam trên máy chủ ở nước ngoài/đám mây của nhà cung cấp nước ngoài, hoặc dùng nền tảng ngoài lãnh thổ để xử lý dữ liệu thu tại Việt Nam, đều là "chuyển dữ liệu xuyên biên giới" → phải lập hồ sơ đánh giá tác động chuyển dữ liệu xuyên biên giới (Mẫu số 09 + hợp đồng giữa bên chuyển và bên nhận + chính sách BVDL của các bên), nộp cơ quan chuyên trách (A05, Bộ Công an). Miễn trừ theo Điều 20.6 Luật không bao gồm dữ liệu khách hàng của doanh nghiệp du lịch; miễn trừ doanh nghiệp nhỏ có thể áp dụng (mục 7). Vi phạm có thể bị phạt đến 5% doanh thu.

### Cited Findings
- NĐ 356 coi việc lưu trữ dữ liệu thu thập tại Việt Nam trên hệ thống máy chủ ở nước ngoài hoặc dịch vụ đám mây của nhà cung cấp nước ngoài là chuyển dữ liệu xuyên biên giới — [China Briefing](https://www.china-briefing.com/china-outbound-news/vietnam-personal-data-protection-regulation-decree-356); [CDLAF](https://cdlaf.vn/cap-nhat-2026-chuyen-du-lieu-xuyen-bien-gioi-theo-nghi-dinh-356-2025-nd-cp-quy-dinh-va-thu-tuc-tuan-thu/)
- Luật 91 định nghĩa chuyển xuyên biên giới gồm cả trường hợp tổ chức, cá nhân "sử dụng nền tảng ngoài lãnh thổ" Việt Nam để xử lý dữ liệu thu thập tại Việt Nam — [VNETWORK – Luật 91](https://www.vnetwork.vn/en-US/news/luat-so-91-2025-qh15/)
- Miễn đánh giá tác động chuyển xuyên biên giới (Điều 20 khoản 6 Luật 91, theo các nguồn): cơ quan nhà nước có thẩm quyền; tổ chức lưu dữ liệu nhân viên của mình trên đám mây ở nước ngoài (điểm b); chủ thể tự chuyển dữ liệu của mình; báo chí; dữ liệu đã công khai hợp pháp; tình huống khẩn cấp; quản lý nhân sự xuyên biên giới theo pháp luật lao động (NĐ 356 Điều 17.3.d) — [thuvienphapluat EN – Law 91](https://thuvienphapluat.vn/van-ban/EN/Bo-may-hanh-chinh/Law-91-2025-QH15-Personal-Data-Protection/665440/tieng-anh.aspx); [VNETWORK](https://www.vnetwork.vn/en-US/news/luat-so-91-2025-qh15/); [China Briefing](https://www.china-briefing.com/china-outbound-news/vietnam-personal-data-protection-regulation-decree-356)
- Hồ sơ: báo cáo theo Mẫu số 09 + bản sao hợp đồng/văn bản ràng buộc bên chuyển và bên nhận + chính sách BVDL của mỗi bên; hồ sơ phải luôn sẵn sàng phục vụ kiểm tra — [CDLAF](https://cdlaf.vn/cap-nhat-2026-chuyen-du-lieu-xuyen-bien-gioi-theo-nghi-dinh-356-2025-nd-cp-quy-dinh-va-thu-tuc-tuan-thu/)
- Thời hạn: nộp trong 60 ngày kể từ ngày chuyển dữ liệu (theo một nguồn); Bộ Công an thẩm định trong 15 ngày và công bố kết quả; cập nhật 6 tháng/lần khi có mục đích mới, và trong 10 ngày khi tái cấu trúc/đổi ngành nghề xử lý dữ liệu — [CDLAF](https://cdlaf.vn/cap-nhat-2026-chuyen-du-lieu-xuyen-bien-gioi-theo-nghi-dinh-356-2025-nd-cp-quy-dinh-va-thu-tuc-tuan-thu/); [China Briefing](https://www.china-briefing.com/china-outbound-news/vietnam-personal-data-protection-regulation-decree-356). Lưu ý: các nguồn mâu thuẫn (có nguồn nói 30 ngày để yêu cầu bổ sung hồ sơ).
- Phạt tối đa 5% doanh thu năm trước cho vi phạm chuyển xuyên biên giới — [China Briefing](https://www.china-briefing.com/china-outbound-news/vietnam-personal-data-protection-regulation-decree-356); [LSVN](https://lsvn.vn/mua-ban-du-lieu-ca-nhan-trai-phep-co-the-bi-phat-toi-10-lan-doanh-thu-a160473.html)
- Bài vendor nêu câu hỏi đưa dữ liệu khách vào ChatGPT có bị coi là chuyển xuyên biên giới theo NĐ 356 — [jazz.security](https://jazz.security/dlp-explained/dlp-basics/does-vietnam-pdpl-require-dlp/) (nguồn thứ cấp, mang tính tiếp thị)

### Inferences
- Cả 3 luồng (CRM trên VPS Malaysia; Brevo – Pháp; nhà cung cấp AI – Mỹ) đều là chuyển xuyên biên giới. Nếu đủ điều kiện miễn trừ doanh nghiệp nhỏ/khởi nghiệp (mục 7) thì có thể chưa phải nộp hồ sơ đến hết 31/12/2030, NHƯNG miễn trừ mất nếu xử lý dữ liệu nhạy cảm (hộ chiếu?) hoặc ≥100.000 chủ thể. Vẫn phải: thông báo trong chính sách rằng dữ liệu được lưu/xử lý ở Malaysia, EU, Mỹ; có hợp đồng/DPA với từng nhà cung cấp.
- Cân nhắc chuyển CRM về VPS đặt tại Việt Nam để bớt một luồng xuyên biên giới khi quy mô vượt ngưỡng miễn trừ.
- Chatbot AI: hiển thị thông báo trước khi chat ("tin nhắn được xử lý bởi nhà cung cấp AI tại Mỹ; không nhập số hộ chiếu/CCCD"), tắt tùy chọn cho nhà cung cấp dùng dữ liệu để huấn luyện, đặt thời hạn lưu log ngắn.

### Gaps
- Chưa đọc nguyên văn danh sách miễn trừ Điều 20.6 Luật và Điều 17 NĐ 356; chưa rõ có miễn trừ khi "chủ thể đồng ý" hay khi dùng SaaS cho mục đích hợp đồng.
- Mốc 60 ngày nộp hồ sơ là theo luật cũ hay NĐ 356 — cần kiểm tra.

## 5. Chia sẻ với đối tác lữ hành: bên kiểm soát hay bên xử lý; hợp đồng cần có

### Takeaway
Đối tác lữ hành tự quyết định cách dùng dữ liệu để vận hành tour (và tự thu hộ chiếu nộp visa) → nhiều khả năng là bên kiểm soát độc lập/đồng kiểm soát, không phải bên xử lý của Trip Xin Chào; Brevo, VPS, nhà cung cấp AI là bên xử lý. Mọi chuyển giao phải có thỏa thuận bằng văn bản với nội dung tối thiểu: mục đích, loại dữ liệu, căn cứ pháp lý, thời hạn xử lý, trách nhiệm BVDL.

### Cited Findings
- NĐ 356: chuyển dữ liệu cho bên khác để xử lý tiếp phải có thỏa thuận chuyển giao bằng văn bản; thỏa thuận phải nêu mục đích, loại dữ liệu, căn cứ pháp lý, thời hạn xử lý và trách nhiệm bảo vệ dữ liệu; NĐ 356 lần đầu quy định nội dung bắt buộc của thỏa thuận chuyển giao — [Lexology – The Next Chapter](https://www.lexology.com/library/detail.aspx?g=837aa7c2-e310-48ee-ada8-b2fa2a71931b); [Rouse 2026](https://rouse.com/insights/news/2026/vietnam-key-developments-in-personal-data-protection-under-decree-no-356-2025-nd-cp-and-issues-businesses-need-to-review)
- Mua bán dữ liệu cá nhân bị cấm, phạt đến 10 lần khoản thu — [LSVN](https://lsvn.vn/mua-ban-du-lieu-ca-nhan-trai-phep-co-the-bi-phat-toi-10-lan-doanh-thu-a160473.html)
- Doanh nghiệp quảng cáo chỉ dùng dữ liệu do bên kiểm soát chuyển giao theo thỏa thuận hoặc tự thu thập (Điều 28) — [VOH](https://voh.com.vn/phap-luat/co-duoc-su-dung-du-lieu-khach-hang-de-quang-cao-tiep-thi-lai-khong-645977.html)

### Inferences
- Hợp đồng đối tác cần: phạm vi dữ liệu chỉ để thực hiện tour; cấm đối tác dùng để tiếp thị riêng; bảo mật, thời hạn xóa; thông báo sự cố cho Trip Xin Chào trong thời hạn ngắn (vd. 24 giờ) để Trip Xin Chào kịp 72 giờ; hỗ trợ yêu cầu của chủ thể; điều khoản bồi hoàn; không chuyển tiếp cho bên thứ ba (khách sạn/nhà xe/đối tác Trung Quốc) trừ khi cần cho tour và được nêu trong thông báo.
- Mô hình hoa hồng theo khách giới thiệu: ghi rõ là hoa hồng dịch vụ du lịch, không phải trả tiền cho dữ liệu — tránh bị diễn giải thành "mua bán dữ liệu".
- Tour Vân Nam: dữ liệu sẽ tiếp tục chuyển sang Trung Quốc (đối tác/cơ quan cấp phép) → là chuyển xuyên biên giới do đối tác thực hiện; chính sách của Trip Xin Chào nên nói rõ.

### Gaps
- Chưa có nguyên văn định nghĩa "bên kiểm soát", "bên kiểm soát và xử lý", "bên xử lý" trong Luật 91 và điều khoản hợp đồng bên xử lý bắt buộc.

## 6. Thông báo vi phạm dữ liệu (sự cố)

### Takeaway
Thời hạn 72 giờ được xác nhận cho (i) sự cố liên quan dữ liệu vị trí/sinh trắc học (thông báo chủ thể + báo cáo cơ quan có thẩm quyền), (ii) lộ/mất dữ liệu nhạy cảm trong tài chính–ngân hàng–tín dụng. Phạm vi nghĩa vụ 72 giờ chung cho mọi sự cố theo Luật 91 chưa xác minh được. Thông báo gửi A05 theo Mẫu số 08 hoặc qua Cổng thông tin quốc gia về BVDLCN.

### Cited Findings
- Thông báo vi phạm gửi Cơ quan chuyên trách BVDLCN (Bộ Công an) theo Mẫu số 08 hoặc qua Cổng thông tin quốc gia về BVDLCN; nội dung tối thiểu theo khoản 1 Điều 28 NĐ 356 — [Thư viện Pháp luật – NĐ 356](https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx)
- Vị trí/sinh trắc học: thông báo chủ thể ≤72 giờ + báo cáo cơ quan có thẩm quyền; tài chính–ngân hàng: ≤72 giờ cho cơ quan chuyên trách và chủ thể khi lộ/mất dữ liệu nhạy cảm — [Thư viện Pháp luật – NĐ 356](https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx); [Lexology](https://www.lexology.com/library/detail.aspx?g=df325cea-156f-4291-aa29-275d88314f30). Một số trang thứ cấp nói 72 giờ áp dụng cho mọi dữ liệu nhạy cảm — mâu thuẫn, chưa xác minh — [dpo.vn](https://dpo.vn/doanh-nghiep-can-lam-gi-khi-de-lo-du-lieu-ca-nhan-khach-hang/)
- Tiêu đề bài tổng hợp nêu "72-Hour Breach Notice" là nghĩa vụ chung của Luật 91 — [bewiseapps](https://bewiseapps.com/doing-business-in-vietnam/intellectual-property-data-and-technology/personal-data-protection) (nguồn thứ cấp)

### Inferences
- Quy trình nội bộ nên đặt mốc 72 giờ cho MỌI sự cố (an toàn hơn), có mẫu thông báo soạn sẵn theo Mẫu 08, nhật ký sự cố lưu ≥5 năm.

### Gaps
- [CHƯA XÁC MINH] Điều khoản Luật 91 về thông báo sự cố chung (NĐ 13 cũ: 72 giờ báo A05 cho mọi vi phạm).

## 7. Miễn trừ/ân hạn cho doanh nghiệp nhỏ, khởi nghiệp, hộ kinh doanh

### Takeaway
Doanh nghiệp siêu nhỏ, nhỏ, khởi nghiệp được miễn/được lựa chọn chưa thực hiện nghĩa vụ lập hồ sơ đánh giá tác động xử lý (DPIA), hồ sơ chuyển xuyên biên giới (TIA) và chỉ định nhân sự/bộ phận BVDLCN trong 5 năm kể từ 01/01/2026 (đến hết 31/12/2030); hộ kinh doanh và doanh nghiệp siêu nhỏ được miễn rộng hơn. Miễn trừ KHÔNG áp dụng nếu: kinh doanh dịch vụ xử lý dữ liệu, trực tiếp xử lý dữ liệu nhạy cảm, hoặc xử lý dữ liệu của số lượng lớn chủ thể (≥100.000 theo các nguồn). Miễn trừ chỉ về thủ tục — các nghĩa vụ đồng ý, thông báo, quyền chủ thể, bảo mật vẫn áp dụng.

### Cited Findings
- Doanh nghiệp nhỏ và khởi nghiệp được chọn không áp dụng một số điều trong 5 năm, trừ trường hợp kinh doanh xử lý dữ liệu, trực tiếp xử lý dữ liệu nhạy cảm hoặc xử lý dữ liệu số lượng lớn chủ thể — [Công báo – Luật 91](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf) (trích đoạn)
- Doanh nghiệp siêu nhỏ, nhỏ, khởi nghiệp được miễn chỉ định DPO và lập/nộp DPIA, TIA trong 5 năm đầu từ 01/01/2026 (NĐ 356) — [China Briefing](https://www.china-briefing.com/china-outbound-news/vietnam-personal-data-protection-regulation-decree-356); Tilleke diễn đạt: tuân thủ DPIA là tùy chọn với doanh nghiệp nhỏ/khởi nghiệp trong 5 năm, còn hộ kinh doanh và doanh nghiệp siêu nhỏ được miễn — [Tilleke & Gibbins](https://www.tilleke.com/insights/new-decree-provides-guidance-for-vietnams-personal-data-protection-law)
- Ngoại lệ: không áp dụng với tổ chức cung cấp dịch vụ xử lý dữ liệu, trực tiếp xử lý dữ liệu nhạy cảm, hoặc xử lý dữ liệu của ≥100.000 chủ thể; ân hạn đến 31/12/2030 (nguồn khác viết "đến 01/01/2031") — [Acclime](https://vietnam.acclime.com/news-insights/vietnams-new-personal-data-protection-law-what-businesses-must-know-before-2026/); [Lexology – Key Compliance Actions](https://www.lexology.com/library/detail.aspx?g=24c6cd2d-19ca-4b6c-acb3-bf7f96f37009); [Grokipedia](https://grokipedia.com/page/Personal_data_protection_in_Vietnam) (nguồn thứ cấp)
- Số điều: một nguồn gắn với Điều 38 Luật + Điều 41 NĐ 356; nguồn khác dẫn Điều 21, 22 — không thống nhất — [Grokipedia](https://grokipedia.com/page/Personal_data_protection_in_Vietnam); [Atsumi & Sakai](https://www.aplawjapan.com/application/files/1417/7502/7641/EN_Newsletter_VNM_048.pdf)

### Inferences
- Trip Xin Chào (nếu là doanh nghiệp siêu nhỏ/nhỏ theo Luật Hỗ trợ DNNVV, hoặc hộ kinh doanh) đủ điều kiện ân hạn — trừ khi tự lưu bản chụp hộ chiếu/CCCD (nếu được coi là nhạy cảm) hoặc danh sách vượt 100.000 người. Khi tái cấu trúc (thành lập công ty mới, sáp nhập, tăng quy mô vượt ngưỡng DN nhỏ), cần đánh giá lại; hồ sơ phải cập nhật trong 10 ngày khi tái cấu trúc (mục 4).
- Danh sách email lead-magnet tăng nhanh — theo dõi số chủ thể, đặt cảnh báo trước ngưỡng 100.000.

### Gaps
- Chưa có nguyên văn điều kiện (Điều 38 Luật / Điều 41 NĐ 356); chưa rõ "số lượng lớn" có đúng là 100.000 và tính lũy kế hay theo năm; chưa rõ cách chứng minh tư cách "khởi nghiệp".

## 8. Thư điện tử/tin nhắn quảng cáo: Nghị định 91/2020/NĐ-CP, dự thảo thay thế, Zalo

### Takeaway
Nghị định 91/2020/NĐ-CP về chống tin nhắn rác, thư điện tử rác, cuộc gọi rác vẫn là văn bản áp dụng; Bộ Công an đã đưa ra dự thảo thay thế toàn bộ (lấy ý kiến khoảng tháng 9/2026, đang thẩm định) — chưa ban hành, chưa có hiệu lực. Dự thảo mở rộng sang OTT (Zalo), yêu cầu tin nhắn/cuộc gọi quảng cáo phải dùng tên định danh (brandname), cấm dùng số điện thoại cá nhân để gửi quảng cáo.

### Cited Findings
- Dự thảo Nghị định chống tin nhắn rác, thư điện tử rác, cuộc gọi rác thay thế toàn bộ NĐ 91/2020; Bộ Công an công bố lấy ý kiến, Bộ Tư pháp thẩm định; chỉ được nhắn/gọi quảng cáo khi có tên định danh, không dùng số điện thoại để gửi tin nhắn/gọi quảng cáo; mở rộng quản lý OTT; đề xuất Cổng thông tin quốc gia chống tin nhắn, email, cuộc gọi rác — [VnEconomy](https://vneconomy.vn/de-xuat-thay-nghi-dinh-91-siet-quan-ly-cuoc-goi-va-tin-nhan-rac.htm); [VnExpress](https://vnexpress.net/bo-cong-an-de-xuat-nhieu-co-che-moi-chong-tin-nhan-cuoc-goi-rac-5120449.html); [LuatVietnam – dự thảo](https://luatvietnam.vn/thong-tin/du-thao-nghi-dinh-chong-tin-nhan-rac-thu-dien-tu-rac-va-cuoc-goi-rac-447610-d10.html); [Doanh nghiệp hội nhập](https://doanhnghiephoinhap.vn/du-thao-nghi-dinh-chong-tin-nhan-rac-cuoc-goi-rac-nhung-diem-moi-doanh-nghiep-va-nguoi-dan-can-luu-y-149589.html)
- Danh sách không quảng cáo (DNC) hiện hành cho phép người dùng từ chối nhận quảng cáo — [Doanh nghiệp hội nhập](https://doanhnghiephoinhap.vn/du-thao-nghi-dinh-chong-tin-nhan-rac-cuoc-goi-rac-nhung-diem-moi-doanh-nghiep-va-nguoi-dan-can-luu-y-149589.html)
- Điều 28 Luật 91: phải có sự đồng ý và cơ chế từ chối nhận quảng cáo (xem mục 2) — [VOH](https://voh.com.vn/phap-luat/co-duoc-su-dung-du-lieu-khach-hang-de-quang-cao-tiep-thi-lai-khong-645977.html)

### Inferences
- [CHƯA XÁC MINH trong phiên này — từ hiểu biết nền về NĐ 91/2020, cần đối chiếu nguyên văn]: chỉ gửi email/tin nhắn quảng cáo khi có sự đồng ý trước; tiêu đề email quảng cáo có nhãn "[QC]" hoặc "[ADV]"; tin nhắn SMS quảng cáo có nhãn "QC"; mỗi email/tin nhắn phải có cách từ chối nhận và việc từ chối phải được xử lý trong thời hạn ngắn (24 giờ); giới hạn tần suất (khoảng 1 tin nhắn/1 email mỗi 24 giờ cho một người nhận trừ khi có thỏa thuận khác); tin nhắn/cuộc gọi quảng cáo chỉ trong khung giờ 7h–22h. Chuỗi 8 email chăm sóc của Trip Xin Chào nên giãn ≥1 ngày/email, có nhãn [QC] với email có mã giảm giá, có link hủy.
- Zalo: nhắn tin quảng cáo từ tài khoản Zalo cá nhân của nhân viên/CTV là rủi ro cao theo dự thảo (cấm dùng số điện thoại cá nhân để gửi quảng cáo) → dùng Zalo OA/ZNS chính thức và chỉ gửi cho người đã đồng ý.
- Email giao dịch (xác nhận đặt tour, gửi PDF được yêu cầu) khác với email quảng cáo; email chứa mã giảm giá 10% là quảng cáo.

### Gaps
- Chưa xác minh nguyên văn NĐ 91/2020 (điều khoản nhãn QC, giờ gửi, tần suất) và chưa rõ dự thảo mới thay đổi giờ/tần suất ra sao.

## 9. Cookie/analytics, lưu log chat AI, điều khoản bảo vệ khi mở rộng (bên xử lý, nhân sự/CTV, thời hạn lưu, DPO)

### Takeaway
Không tìm thấy quy định riêng về cookie; quảng cáo theo hành vi/cá nhân hóa (pixel, retargeting) cần sự đồng ý theo dõi (Điều 28 Luật 91). DPO nội bộ (khi phải có) cần trình độ cao đẳng trở lên, ≥2 năm kinh nghiệm liên quan và được đào tạo về BVDLCN; dịch vụ DPO thuê ngoài phải là pháp nhân Việt Nam có chứng nhận của Bộ Công an. Hồ sơ phải cập nhật 6 tháng/lần và trong 10 ngày khi tái cấu trúc.

### Cited Findings
- Quảng cáo cá nhân hóa/theo hành vi chỉ khi khách đồng ý cho theo dõi, thu thập — [VOH](https://voh.com.vn/phap-luat/co-duoc-su-dung-du-lieu-khach-hang-de-quang-cao-tiep-thi-lai-khong-645977.html)
- DPO nội bộ: cao đẳng trở lên, ≥2 năm kinh nghiệm trong lĩnh vực quy định, đào tạo pháp lý và nghiệp vụ BVDLCN; nhân sự bộ phận BVDLCN cũng phải đáp ứng điều kiện như DPO; đơn vị cung cấp dịch vụ phải là pháp nhân Việt Nam, có chứng nhận dịch vụ xử lý dữ liệu do Bộ Công an cấp — [Lexology – The Next Chapter](https://www.lexology.com/library/detail.aspx?g=837aa7c2-e310-48ee-ada8-b2fa2a71931b); [VILAF](https://www.vilaf.com.vn/blog/vietnams-new-personal-data-protection-decree-key-compliance-requirements-effective-immediately/)
- Hồ sơ DPIA/TIA cập nhật 6 tháng/lần khi có mục đích mới; trong 10 ngày khi tái cấu trúc hoặc thay đổi ngành nghề xử lý dữ liệu — [China Briefing](https://www.china-briefing.com/china-outbound-news/vietnam-personal-data-protection-regulation-decree-356)
- Danh mục nhạy cảm theo NĐ 356 không còn "lịch sử hoạt động trên không gian mạng" — [Wiki Legal](https://wikilegal.vn/nghi-dinh-356-2025-nd-cp-diem-moi-ve-bao-ve-du-lieu-ca-nhan/)

### Inferences
- Cookie banner: tách cookie cần thiết với cookie phân tích/quảng cáo (Facebook Pixel, Google Ads); chỉ tải pixel quảng cáo sau khi người dùng đồng ý — đáp ứng Điều 28 và nguyên tắc "không đồng ý mặc định".
- Log chat AI: lưu ngắn (vd. 90 ngày) trừ khi chuyển thành lead có đồng ý; cấm nhập số hộ chiếu/CCCD vào chat; ẩn danh hóa trước khi dùng để cải thiện kịch bản.
- Nhân sự/CTV: cam kết bảo mật, phân quyền CRM theo vai trò, không xuất file danh sách khách, thu hồi quyền ngay khi nghỉ; CTV nên ký thỏa thuận như bên xử lý; cấm CTV dùng Zalo cá nhân để quảng cáo hàng loạt.
- Bảng thời hạn lưu gợi ý: lead không chuyển đổi — xóa/ẩn danh sau 24 tháng không tương tác; khách đã đi tour — theo nghĩa vụ kế toán/thuế (chứng từ) + dữ liệu tiếp thị chỉ khi còn đồng ý; bản chụp hộ chiếu — xóa trong 30 ngày sau tour; log đồng ý — lưu suốt thời gian xử lý + thời hiệu khiếu nại (gợi ý, không phải quy định).
- Khi tái cấu trúc (chuyển hộ kinh doanh → công ty, sáp nhập): chuyển giao cơ sở dữ liệu khách hàng là "chuyển giao dữ liệu" — chính sách nên có điều khoản báo trước về chuyển giao khi tái cấu trúc, và cập nhật hồ sơ trong 10 ngày.

### Gaps
- Không tìm thấy quy định riêng về cookie hoặc về thời hạn lưu trữ chung trong NĐ 356.
- Chưa rõ ngưỡng bắt buộc chỉ định DPO sau thời hạn ân hạn (Điều 33 Luật theo một nguồn — [bewiseapps](https://bewiseapps.com/doing-business-in-vietnam/intellectual-property-data-and-technology/personal-data-protection)).
- Chưa tìm được văn bản riêng về AI (Luật Trí tuệ nhân tạo, nếu có) ràng buộc log chatbot.
