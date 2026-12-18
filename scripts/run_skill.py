#!/usr/bin/env python3
"""Python runner and input validator for xnk-fda-ce-ul-export-standards."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "271",
  "slug": "xnk-fda-ce-ul-export-standards",
  "title": "Chuẩn bị tiêu chuẩn kỹ thuật FDA, CE, UL đưa hàng vào thị trường Mỹ/EU",
  "description": "Hướng dẫn lộ trình đăng ký mã số FDA, lập hồ sơ kỹ thuật CE Marking (EU) và chứng nhận an toàn điện UL/FCC (Mỹ) để sản phẩm xuất khẩu thông quan thuận lợi và lưu hành hợp pháp.",
  "category": "Xuất Nhập Khẩu, Hải quan & Logistics",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Nhóm sản phẩm xuất khẩu",
      "detail": "Thực phẩm, mỹ phẩm, thiết bị y tế, thiết bị điện/điện tử, hay máy móc công nghiệp."
    },
    {
      "field": "Thành phần & Thông số kỹ thuật",
      "detail": "Bảng thành phần (Ingredients), sơ đồ mạch điện, vật liệu tiếp xúc, điện áp sử dụng."
    },
    {
      "field": "Thị trường mục tiêu",
      "detail": "Hoa Kỳ (FDA/FCC/UL) hay Liên minh Châu Âu (CE/RoHS/REACH)."
    },
    {
      "field": "Kênh phân phối & Nhãn mác dự kiến",
      "detail": "Bán B2B truyền thống hay bán lẻ/Amazon (để xác định yêu cầu nhãn cảnh báo và đại diện tại nước sở tại)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định đúng bộ tiêu chuẩn bắt buộc theo thị trường",
      "actions": [
        "Mỹ: Thực phẩm/Mỹ phẩm/Thiết bị y tế -> FDA; Thiết bị điện tử không dây/có mạch số -> FCC; An toàn điện (thường do nhà bán lẻ/Amazon yêu cầu) -> UL/ETL.",
        "EU: Xác định các Chỉ thị (Directives) áp dụng cho sản phẩm (ví dụ: LVD, EMC, RoHS, RED, Machinery) để gắn dấu CE."
      ]
    },
    {
      "stepTitle": "Thực hiện quy trình đăng ký FDA (nếu xuất thực phẩm/mỹ phẩm sang Mỹ)",
      "actions": [
        "Đăng ký mã số cơ sở sản xuất (Food Facility Registration - FFR) và chỉ định Đại diện tại Mỹ (US Agent).",
        "Đăng ký FCE/SID (nếu là thực phẩm đóng hộp axit thấp), rà soát nhãn sản phẩm chuẩn FDA (Nutrition Facts, Allergens), và khai báo Prior Notice trước mỗi chuyến hàng đến Mỹ."
      ]
    },
    {
      "stepTitle": "Thực hiện quy trình chứng nhận CE Marking (nếu xuất sang EU)",
      "actions": [
        "Gửi mẫu đi thử nghiệm (Testing) tại phòng thí nghiệm đạt chuẩn ISO/IEC 17025 (hoặc Tổ chức đánh giá sự phù hợp Notified Body nếu thuộc nhóm rủi ro cao).",
        "Lập Hồ sơ kỹ thuật (Technical File) và ký Tuyên bố hợp chuẩn (Declaration of Conformity - DoC) cùng gắn dấu CE đúng tỷ lệ."
      ]
    },
    {
      "stepTitle": "Chuẩn bị chứng nhận UL / FCC (nếu là thiết bị điện/điện tử sang Mỹ)",
      "actions": [
        "Phân biệt chứng nhận UL (cho sản phẩm hoàn chỉnh) và UL Recognized (cho linh kiện); thực hiện kiểm tra nhà máy định kỳ (Follow-up Service) nếu dùng dấu UL.",
        "Thực hiện đo kiểm phát xạ điện từ theo FCC Part 15 (SDOC hoặc Certification)."
      ]
    },
    {
      "stepTitle": "Hoàn thiện nhãn bao bì và duy trì tuân thủ định kỳ",
      "actions": [
        "Rà soát nội dung nhãn sản phẩm, hướng dẫn sử dụng, ký hiệu cảnh báo và thông tin US Agent / EU Authorized Representative trước khi in ấn.",
        "Gia hạn đăng ký FDA định kỳ (tháng 10-12 các năm chẵn) và cập nhật Technical File khi có thay đổi thiết kế hoặc nhà cung cấp linh kiện."
      ]
    }
  ],
  "rules": [
    "FDA KHÔNG cấp 'Giấy chứng nhận FDA' chính thức cho cơ sở thực phẩm/mỹ phẩm thông thường; việc đăng ký FFR chỉ cấp mã số quản lý (doanh nghiệp cảnh giác với các đơn vị quảng cáo bán 'Chứng nhận FDA giả').",
    "Với mỗi lô hàng thực phẩm xuất sang Mỹ, BẮT BUỘC phải khai báo Prior Notice với FDA trước khi hàng đến cảng Mỹ (tối thiểu 2-8 giờ tùy phương thức vận tải).",
    "Dấu CE tự công bố (DoC) đòi hỏi doanh nghiệp phải có Hồ sơ kỹ thuật (Technical File) lưu giữ tại EU (thông qua Authorized Representative) tối thiểu 10 năm."
  ],
  "pitfalls": [
    "Mua các tờ 'Chứng nhận FDA' trôi nổi giá rẻ không có US Agent hợp lệ và không khai Prior Notice khi xuất hàng, dẫn đến hàng bị CBP/FDA giữ tại cảng Mỹ và tiêu hủy.",
    "Tự ý in logo CE (hoặc nhầm lẫn với logo 'China Export') lên sản phẩm mà không có Test Report và Declaration of Conformity.",
    "Sai định dạng bảng thành phần dinh dưỡng (Nutrition Facts) hoặc thiếu cảnh báo dị ứng trên bao bì thực phẩm xuất Mỹ."
  ],
  "checklist": [
    "Ma trận tiêu chuẩn kỹ thuật bắt buộc theo sản phẩm và thị trường (Mỹ vs EU).",
    "Lộ trình đăng ký FDA, US Agent và quy trình khai Prior Notice cho từng lô hàng.",
    "Danh mục tài liệu cần có trong Hồ sơ kỹ thuật (Technical File) và mẫu Declaration of Conformity (CE).",
    "Checklist kiểm tra nhãn bao bì xuất khẩu đạt chuẩn FDA/EU."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
