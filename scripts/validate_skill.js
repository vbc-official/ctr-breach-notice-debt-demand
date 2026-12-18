#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "122",
  "slug": "ctr-breach-notice-debt-demand",
  "title": "Soạn Thông báo vi phạm và Công văn thu hồi công nợ quá hạn 3 cấp độ",
  "description": "Soạn thảo Bộ 3 văn bản Thông báo vi phạm nghĩa vụ và Công văn thu hồi công nợ quá hạn theo 3 cấp độ leo thang (Cấp độ 1: Nhắc nhở thiện chí; Cấp độ 2: Cảnh báo chế tài & Ngừng dịch vụ; Cấp độ 3: Tối hậu thư trước khi khởi kiện VIAC/Tòa án).",
  "category": "Hợp đồng B2B & Hành chính Nghị định 30/2020",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin Hai Bên & Hợp đồng",
      "detail": "Tên pháp nhân, số hợp đồng, số hóa đơn quá hạn, ngày đến hạn thanh toán."
    },
    {
      "field": "Số tiền nợ & Lãi chậm trả",
      "detail": "Nợ gốc quá hạn, số ngày quá hạn, lãi suất chậm trả theo hợp đồng (hoặc theo LTM/BLDS)."
    },
    {
      "field": "Cấp độ văn bản cần soạn",
      "detail": "Cấp độ 1 (Nhắc nợ nhẹ nhàng), Cấp độ 2 (Cảnh báo chế tài), hay Cấp độ 3 (Thông báo cuối cùng trước khởi kiện)."
    },
    {
      "field": "Biện pháp chế tài áp dụng",
      "detail": "Tạm ngừng giao hàng/khóa tài khoản SaaS, tính lãi phạt, yêu cầu ký lịch trả nợ, hoặc chấm dứt hợp đồng."
    },
    {
      "field": "Thời hạn chót (Deadline)",
      "detail": "Số ngày hoặc ngày cụ thể buộc đối tác phải thanh toán/khắc phục."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định Cấp độ leo thang và Kiểm tra hồ sơ chứng từ nợ",
      "actions": [
        "Rà soát lại Hợp đồng, Biên bản nghiệm thu, Hóa đơn GTGT và Biên bản đối chiếu công nợ để chắc chắn bên mình đã hoàn thành 100% nghĩa vụ.",
        "Chọn cấp độ phù hợp: Cấp 1 (quá hạn 7-15 ngày), Cấp 2 (quá hạn 16-45 ngày), Cấp 3 (quá hạn > 45 ngày hoặc đối tác có dấu hiệu né tránh)."
      ]
    },
    {
      "stepTitle": "Soạn thảo Cấp độ 1: Công văn Nhắc nhở thanh toán thiện chí",
      "actions": [
        "Giữ giọng văn lịch sự, hợp tác; nhắc lại số hợp đồng, số hóa đơn, ngày đến hạn và số tiền chưa thanh toán.",
        "Đề nghị đối tác kiểm tra lại lịch thanh toán hoặc phản hồi nếu có vướng mắc chứng từ trong vòng 05 ngày làm việc."
      ]
    },
    {
      "stepTitle": "Soạn thảo Cấp độ 2: Thông báo Vi phạm & Cảnh báo áp dụng chế tài",
      "actions": [
        "Chuyển sang giọng văn nghiêm túc, viện dẫn điều khoản vi phạm và chế tài trong Hợp đồng/Luật Thương mại.",
        "Thông báo rõ: Nếu không thanh toán trong 05-07 ngày làm việc, sẽ tạm ngừng cung cấp hàng hóa/dịch vụ (theo Điều 308 LTM) và bắt đầu tính lãi suất chậm trả + phạt vi phạm."
      ]
    },
    {
      "stepTitle": "Soạn thảo Cấp độ 3: Tối hậu thư (Final Demand Letter) trước khởi kiện",
      "actions": [
        "Nêu rõ tổng dư nợ gốc + lãi chậm trả tạm tính đến ngày lập văn bản; đính kèm Bảng kê công nợ chi tiết.",
        "Ấn định thời hạn cuối cùng (05-07 ngày) để thanh toán hoặc ký Thỏa thuận lộ trình trả nợ; tuyên bố sẽ nộp đơn khởi kiện tại Tòa án/VIAC, yêu cầu áp dụng biện pháp khẩn cấp tạm thời và công khai thông tin vụ kiện nếu không hợp tác."
      ]
    },
    {
      "stepTitle": "Hướng dẫn phương thức Tống đạt tạo chứng cứ pháp lý",
      "actions": [
        "Gửi bản cứng có ký tên, đóng dấu qua Bưu điện chuyển phát nhanh (VNPost/ViettelPost) có báo phát tới đúng địa chỉ trụ sở trên Giấy ĐKDN.",
        "Đồng thời gửi bản scan qua email chính thức của người đại diện/kế toán đối tác ghi trong hợp đồng để khóa chặt bằng chứng đã thông báo."
      ]
    }
  ],
  "rules": [
    "Lãi chậm trả theo BLDS 2015 (Điều 357 & 468.2): Nếu không thỏa thuận lãi chậm trả thì áp dụng 10%/năm; nếu có thỏa thuận thì theo hợp đồng (nhưng hợp đồng thương mại theo Điều 306 LTM 2005 áp dụng lãi nợ quá hạn trung bình trên thị trường).",
    "Công thức lãi chậm trả = Nợ gốc quá hạn x (Lãi suất năm / 365) x Số ngày quá hạn thực tế.",
    "Nguyên tắc chứng cứ: Mọi thông báo đơn phương chấm dứt hợp đồng hoặc tạm ngừng dịch vụ chỉ hợp pháp khi có bằng chứng đã gửi thông báo bằng văn bản cho bên kia."
  ],
  "pitfalls": [
    "Chỉ nhắn tin Zalo hoặc gọi điện đòi nợ miệng, đến khi ra Tòa không có văn bản chứng minh đã yêu cầu thanh toán và thời điểm phát sinh vi phạm.",
    "Dùng lời lẽ đe dọa trái pháp luật (đe dọa bôi nhọ danh dự trên mạng xã hội, cử người đến quấy rối) gây phản tác dụng và vi phạm pháp luật.",
    "Gửi công văn đến địa chỉ văn phòng giao dịch mà quên gửi về địa chỉ trụ sở chính trên Đăng ký kinh doanh, dẫn đến đối tác chối bỏ việc đã nhận thông báo."
  ],
  "checklist": [
    "Bộ 03 Công văn thu hồi công nợ quá hạn (Cấp độ 1, 2, 3) chuẩn thể thức NĐ 30/2020/NĐ-CP.",
    "Bảng kê chi tiết hóa đơn quá hạn và công thức tạm tính lãi chậm trả.",
    "Viện dẫn chính xác điều khoản hợp đồng và căn cứ Luật Thương mại 2005 / BLDS 2015.",
    "Hướng dẫn tống đạt qua chuyển phát nhanh có báo phát + email để làm chứng cứ khởi kiện."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
