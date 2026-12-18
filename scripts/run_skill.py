#!/usr/bin/env python3
"""Python runner and input validator for ctr-breach-notice-debt-demand."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
