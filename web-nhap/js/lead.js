/* Trip Xin Chào · nối trang bán hàng vào back-office.
   Mọi biểu mẫu gửi về /api/yeu-cau, cùng cửa với trang hoi.html đang chạy, nên lead vào thẳng CRM ở /noibo/.
   Cửa này hiện nhận: ten, lien_he, email, thoi_gian, noi_dung, dong_y.
   Những thứ CRM chưa có ô riêng (tour, số người, ngân sách, nguồn quảng cáo, mã giới thiệu, loại yêu cầu)
   được ghi thành từng dòng ở đầu noi_dung, và gửi kèm thành trường riêng để sau này máy chủ đọc thẳng. */
(function () {
  'use strict';
  var CUA = '/api/yeu-cau';
  var GIA = '/noibo/cong/gia-tour';
  var q = new URLSearchParams(location.search);

  /* Nguồn khách: giữ suốt phiên, để khách đi qua mấy trang vẫn biết đến từ quảng cáo nào. */
  var KHOA = 'txc-nguon', nguon = {};
  try { nguon = JSON.parse(sessionStorage.getItem(KHOA) || '{}'); } catch (e) { nguon = {}; }
  ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'ref'].forEach(function (k) { if (q.get(k)) nguon[k] = q.get(k).slice(0, 80); });
  if (!nguon.trang_dau) nguon.trang_dau = location.pathname;
  try { sessionStorage.setItem(KHOA, JSON.stringify(nguon)); } catch (e) { /* không lưu được thì thôi */ }

  function lay(id) { var e = document.getElementById(id); return e ? e.value.trim() : ''; }

  /* Danh sách tour và giá do back-office quản lý. Không lấy được thì trả về rỗng, trang tự ẩn giá. */
  function layTour() {
    return fetch(GIA, { credentials: 'omit' }).then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (d) { return d.tour || []; }).catch(function () { return []; });
  }

  /* Gắn một biểu mẫu. o = { loai: 'nhan_qua' | 'bao_gia' | 'giu_cho', tuyen, ma, sau: đường dẫn trang cảm ơn } */
  function gan(f, o) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var ten = f.querySelector('[name=ten]'), sdt = f.querySelector('[name=sdt]'), em = f.querySelector('[name=em]'), dy = f.querySelector('[name=dy]');
      var loi = [
        [ten, !ten.value.trim()],
        [sdt, !/^\+?\d{9,11}$/.test(sdt.value.replace(/[\s.]/g, ''))],
        [em, !!em && !!em.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em.value.trim())],
        [dy, !dy.checked]
      ], dau = null;
      loi.forEach(function (x) {
        if (!x[0]) return;
        var b = f.querySelector('[data-loi=' + x[0].name + ']'); if (b) b.hidden = !x[1];
        x[0].setAttribute('aria-invalid', x[1] ? 'true' : 'false'); if (x[1] && !dau) dau = x[0];
      });
      var bao = f.querySelector('[data-bao]'), nut = f.querySelector('button[type=submit]');
      bao.hidden = true;
      if (dau) { dau.focus(); return; }

      var them = {
        loai: o.loai, tuyen: o.tuyen || '', ma_tour: o.ma || '',
        so_nguoi: (f.querySelector('[name=sn]') || {}).value || '',
        ngan_sach: (f.querySelector('[name=ns]') || {}).value || '',
        ngay_di: (f.querySelector('[name=nd]') || {}).value || ''
      };
      var nhan = { nhan_qua: 'Nhận quà', bao_gia: 'Xin báo giá', giu_cho: 'Xin giữ chỗ' }[o.loai] || o.loai;
      var dong = ['[' + nhan + (o.tuyen ? ': ' + o.tuyen : '') + ']'];
      if (them.ngay_di) dong.push('Ngày đi: ' + them.ngay_di);
      if (them.so_nguoi) dong.push('Số người: ' + them.so_nguoi);
      if (them.ngan_sach) dong.push('Ngân sách mỗi người: ' + them.ngan_sach);
      var ng = Object.keys(nguon).map(function (k) { return k + '=' + nguon[k]; }).join(' · ');
      if (ng) dong.push('Nguồn: ' + ng);
      var gc = f.querySelector('[name=gc]'); if (gc && gc.value.trim()) dong.push('Khách ghi: ' + gc.value.trim());

      var than = {
        ten: ten.value.trim(), lien_he: sdt.value.trim(), email: em ? em.value.trim() : '',
        thoi_gian: (f.querySelector('[name=tg]') || {}).value || them.ngay_di || 'Chưa rõ',
        noi_dung: dong.join('\n'), dong_y: true,
        /* trường thêm: máy chủ hiện có thể bỏ qua */
        loai: them.loai, tuyen: them.tuyen, ma_tour: them.ma_tour, so_nguoi: them.so_nguoi, ngan_sach: them.ngan_sach, nguon: nguon
      };
      nut.disabled = true;
      fetch(CUA, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(than) })
        .then(function (r) { return r.ok; }).catch(function () { return false; })
        .then(function (ok) {
          nut.disabled = false;
          if (!ok) { bao.hidden = false; bao.textContent = 'Chưa gửi được. Bạn thử lại sau ít phút, hoặc bấm nút Hỗ trợ ở góc dưới để nhắn Zalo.'; return; }
          try { sessionStorage.setItem('txc-vua-gui', JSON.stringify({ loai: o.loai, tuyen: o.tuyen || '', ma: o.ma || '', ten: than.ten, co_email: !!than.email })); } catch (e2) { /* bỏ qua */ }
          location.href = o.sau || 'cam-on.html';
        });
    });
  }

  window.TXC = { gan: gan, layTour: layTour, q: q, nguon: nguon };
})();
