import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
