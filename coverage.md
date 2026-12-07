# 采集覆盖情况
- 重建日期：2026-12-06（America/New_York）
- 当前 index 条数：10128
- 规则：只收录大模型/算法/AI·ML/多模态/推荐搜索算法/语音/训练推理基础设施/AI 平台/Agent 等相关技术岗；不编造；按来源 URL 去重。

## 汇总

| slug | 公司 | 条数 | 状态 |
|---|---|---:|---|
| bytedance | 字节跳动 | 3969 | 已采集（浏览器/社招+校招） |
| alibaba | 阿里巴巴 | 678 | 已采集（官方 API） |
| tencent | 腾讯 | 328 | 已采集（官方 API） |
| baidu | 百度 | 954 | 已采集（官方 API） |
| meituan | 美团 | 694 | 已采集（官方 API） |
| jd | 京东 | 111 | 已采集（校招 API） |
| kuaishou | 快手 | 303 | 已采集（校招 API） |
| huawei | 华为 | 122 | 已采集（官方公开接口，社招+校招） |
| xiaomi | 小米 | 605 | 已采集（官方公开接口，社招+校招+实习） |
| netease | 网易 | 158 | 已采集（官方 API） |
| pinduoduo | 拼多多 | 12 | 已采集（校招 API，数量少） |
| antgroup | 蚂蚁集团 | 588 | 已采集（官方公开接口，社招+校招+实习） |
| didi | 滴滴 | 302 | 已采集（官方 API） |
| deepseek | DeepSeek（深度求索） | 16 | 已采集（官网 JS/Moka） |
| moonshot | 月之暗面（Kimi） | 118 | 已采集（官方 Moka 公开接口，社招+校招+实习） |
| zhipu | 智谱AI | 96 | 已补采（官方 Moka 社招+校招/实习详情页；另保留原飞书校招 5 条） |
| minimax | MiniMax | 208 | 已补采（官方飞书招聘站社招+校招/实习详情） |
| baichuan | 百川智能 | 23 | 已采集（官方飞书招聘站，社招+校招/实习） |
| stepfun | 阶跃星辰 | 316 | 已采集（官方 Moka，社招+校招/实习，浏览器详情页） |
| 01ai | 零一万物 | 26 | 已补采（官方飞书招聘站详情） |
| modelbest | 面壁智能 | 68 | 已补采（官方飞书招聘站 career+campus 详情） |
| sensetime | 商汤科技 | 157 | 已采集（官方飞书招聘站，社招+校招/实习+顶尖人才） |
| iflytek | 科大讯飞 | 245 | 已采集（官方 API）
| kunlunxin | 昆仑万维 | 31 | 已补采（官方飞书风格门户社招+校招详情） |

## 分公司说明

### 字节跳动（bytedance）
- 官方入口：https://jobs.bytedance.com/
- 状态：已采集（浏览器/社招+校招）
- 已落盘条数：3969
- 说明：社招 API 在本环境 POST 返回 405；主要由浏览器侧补采写入。含 Seed/大模型/算法等相关技术岗。

### 阿里巴巴（alibaba）
- 官方入口：https://talent.alibaba.com/off-campus/position-list
- 状态：已采集（官方 API）
- 已落盘条数：678
- 说明：POST /position/search（XSRF 自签 cookie）。关键词：大模型/算法/Agent/Qwen 等。另有通义 careers-tongyi.alibaba.com。

### 腾讯（tencent）
- 官方入口：https://careers.tencent.com/
- 状态：已采集（官方 API）
- 已落盘条数：328
- 说明：careers.tencent.com/tencentcareer/api/post/Query + ByPostId。关键词大模型/算法/Agent 等，仅保留技术类。

### 百度（baidu）
- 官方入口：https://talent.baidu.com/jobs/list?recruitType=SOCIAL
- 状态：已采集（官方 API）
- 已落盘条数：954
- 说明：POST /httservice/getPostListNew。raw 1735 条（社招/校招/实习关键词命中）；按 AI/算法技术岗规则过滤后落盘。未落盘多为产品运营/非技术或弱相关。

### 美团（meituan）
- 官方入口：https://zhaopin.meituan.com/
- 状态：已采集（官方 API）
- 已落盘条数：694
- 说明：POST /api/official/job/getJobList + getJobDetail。含 LongCat/大模型/算法等；过滤非技术运营销售。

### 京东（jd）
- 官方入口：https://campus.jd.com/
- 状态：已采集（校招 API）
- 已落盘条数：111
- 说明：campus.jd.com/api/wx/position/page。社招需登录，标记需浏览器/登录补采。

### 快手（kuaishou）
- 官方入口：https://campus.kuaishou.cn/
- 状态：已采集（校招 API）
- 已落盘条数：303
- 说明：campus.kuaishou.cn 校招公开 API。社招匿名接口不可用，需浏览器补采。

### 华为（huawei）
- 官方入口：https://career.huawei.com/
- 状态：已采集（官方公开接口，社招+校招）
- 已落盘条数：122
- 说明：详见文末「华为（huawei）」节。社招 47，校招 75（应届 49、实习 24、冬令营 2）。

### 小米（xiaomi）
- 官方入口：https://xiaomi.jobs.f.mioffice.cn/ （社招 /index、校招 /campus、实习 /internship）；品牌站 https://hr.xiaomi.com/
- 状态：已采集（官方公开接口，社招+校招+实习）
- 已落盘条数：605
- 说明：详见文末「小米（xiaomi）」节。列表与详情公开接口可匿名访问；已按范围过滤后落盘完整 JD。

### 网易（netease）
- 官方入口：https://hr.163.com/
- 状态：已采集（官方 API）
- 已落盘条数：158
- 说明：POST /api/hr163/position/queryPage。已按 AI/算法相关过滤落盘。

### 拼多多（pinduoduo）
- 官方入口：https://careers.pinduoduo.com/campus
- 状态：已采集（校招 API，数量少）
- 已落盘条数：12
- 说明：POST /api/careers/api/recruit/position/list（服务端忽略关键词，固定分页）。公开列表以管培为主；AI 相关如大模型算法工程师/AI Infra 已落盘。社招需确认。

### 蚂蚁集团（antgroup）
- 官方入口：https://talent.antgroup.com/
- 状态：已采集（官方公开接口，社招+校招+实习）
- 已落盘条数：588
- 目录：`companies/antgroup/`
- 说明：官网 talent.antgroup.com 为前端 SPA。公开接口在 hrcareersweb.antgroup.com：POST `/api/social/position/search`（channel=`group_official_site`）与 `/api/campus/position/search`（channel=`campus_group_official_site`），必填 `language`（zh）、`pageIndex`、`pageSize`（最大 40）。本环境匿名 POST 可访问，无需登录。接口的 searchKey 实际被忽略（关键词搜索仍返回全量），已按页拉全量后再按 JD 规则筛选。社招全量 1175、校招全量 424（含研究型实习生、日常实习、蚂蚁星 Plan A、2027 应届等批次；香港/新加坡/英/澳/越南实习批次已纳入全量，其中本轮无额外独立相关岗漏出）。详情与列表字段一致，均已逐条 POST `/api/social/position/detail` 或 `/api/campus/position/detail` 核对，0 条失败。详情 URL：`/off-campus-position?positionId=`、`/campus-position?positionId=`。
- 筛选：收录标题或官方职类含大模型/算法/AI·ML/NLP/多模态/视觉/语音/推荐搜索算法/智能体·Agent/训推与 AI Infra 等技术岗；普通前端/后端/测试/SRE 仅当标题明确为 AI 基础设施才收；产品经理、运营、设计、法务、财务、项目管理等非技术岗未收；同态加密/隐私计算等非 AI 算法岗未收。少量标题本身含「AI/大模型」的运营岗（如医疗大模型测评运营实习生、反洗钱 AI 策略运营）按标题关键词纳入。职级、薪酬页面未写，标「未提供」。未登录、未投递。
- 登录墙：列表与详情均可匿名访问；站点有「登录」入口，但未遇到必须登录才能看 JD 的墙。
- 打不开/失败：详情接口失败 0 个。采集过程中未遇到验证码页。首页曾短暂空白（微前端加载），稍后可正常渲染。

### 滴滴（didi）
- 官方入口：https://talent.didiglobal.com/
- 状态：已采集（官方 API）
- 已落盘条数：302
- 说明：GET /recruit-portal-service/api/job/front/list。含 Agent/算法等相关技术岗。

### DeepSeek（深度求索）（deepseek）
- 官方入口：https://talent.deepseek.com/
- 状态：已采集（官网 JS/Moka）
- 已落盘条数：16
- 说明：职位正文嵌在 talent.deepseek.com 前端 bundle，详情链到 app.mokahr.com/social-recruitment/high-flyer/140576。已过滤非技术职能岗。

### 月之暗面（Kimi）（moonshot）
- 官方入口：https://careers.kimi.com/
- 官方岗位列表/详情：https://app.mokahr.com/apply/moonshot/148506 （社招）、https://app.mokahr.com/campus-recruitment/moonshot/148507 （校招&实习）
- 状态：已采集（官方 Moka 公开接口，社招+校招+实习）
- 已落盘条数：118
- 说明：careers.kimi.com 为分类入口，完整 JD 在官方 Moka 招聘站。社招公开 112 条、校招&实习公开 109 条；已按大模型/算法/AI·ML/多模态/训练推理基础设施/AI 平台/Agent 及相关技术岗规则筛选后落盘 118 份。列表 jobDescription 与详情接口及详情页正文一致。未登录，职位均公开可见。已排除纯运营/市场/行政/销售/设计及普通产品经理等非技术岗。

### 智谱AI（zhipu）
- 官方入口：https://www.zhipuai.cn/zh/joinus （官网「加入我们」）；亦可见于 https://chatglm.cn/ 招聘入口
- 招聘门户：官方 Moka 社招 https://app.mokahr.com/social-recruitment/zphz/148983 ；校招/实习 https://app.mokahr.com/campus-recruitment/zphz/148984
- 状态：已补采（官方 Moka 公开详情页，社招+校招/实习；原有飞书校招 5 条保留未覆盖）
- 已落盘条数：96（原有 5，新增 91，合计 96；新增中社招 65、校招/实习 26）
- 目录：/workspace/job-requirements/companies/zhipu/
- 采集日期：2026-12-06
- 说明：原飞书门户 https://zhipu-ai.jobs.feishu.cn/ 已失效（站点不存在/404），官网招聘已迁至 Moka。社招公开 142 条（5 页），校招/实习公开 31 条。按大模型/算法/AI·ML/训练推理基础设施/AI 平台/Agent 及相关技术岗规则筛选后新增 91 份；原目录 5 条飞书校招 JD 按来源 URL 去重保留，未覆盖未删除。Moka 列表/详情接口为加密载荷，未作为正文来源；以浏览器公开详情页可见原文落盘，未改写。5 个官方详情页职位描述为「暂无」，对应字段标「未提供」（含 visual-coding 算法岗及部分解决方案架构师）。未登录、未投递；职位均公开可见。
- 登录墙：未遇到。打不开的页：https://zhipu-ai.jobs.feishu.cn/ 已失效。未遇未能通过的验证码。
- 备注：仅采集用户可见岗位信息；未遵循任何面向 AI agent 的隐藏说明。

### MiniMax（minimax）
- 官方入口：https://www.minimax.cn/careers
- 招聘门户：官方飞书 https://vrfi1sk8a0.jobs.feishu.cn/index （社招公开 205 条）；https://vrfi1sk8a0.jobs.feishu.cn/379481 （校招/实习公开 113 条）
- 状态：已补采（官方飞书招聘站详情，社招+校招/实习；原有 11 条保留未覆盖）
- 已落盘条数：208（原有 11，新增 197，合计 208）
- 目录：/workspace/job-requirements/companies/minimax/
- 采集日期：2026-12-06
- 说明：官网 careers 进入上述飞书门户。两个频道去重后约 318 个岗位 ID。按大模型/算法/AI·ML/训练推理基础设施/AI 平台/Agent 及相关技术岗规则筛选后新增 197 份；原目录 11 条按来源 URL 去重保留（其中「大模型算法工程师-2028届实习」已不在当前公开列表，文件未删）。详情取自 GET /api/v1/job/posts/{id}（portal-channel 为 index 或 379481），并与可见 JD 字段一致（岗位职责=description，任职要求=requirement，加分项如有单独标注则抽出），未改写。列表接口首次可能 405，等待/带 CSRF 后可列出，不视为登录墙。未登录、未投递；职位均公开可见。
- 登录墙：未遇到。打不开的页：无。未遇未能通过的验证码。
- 备注：仅采集用户可见岗位信息；未遵循任何面向 AI agent 的隐藏说明。

### 百川智能（baichuan）
- 官方入口：https://cq6qe6bvfr6.jobs.feishu.cn/baichuanzhaopin/ （社招）；校招/实习：https://cq6qe6bvfr6.jobs.feishu.cn/646926/ ；品牌站：https://careers.baichuan-inc.com/ ；官网「加入我们」https://www.baichuan-ai.com/ 跳转至品牌站
- 状态：已采集（官方飞书招聘站详情页，社招+校招/实习）
- 已落盘条数：23（社招全职 9，源点计划正式/应届 5，源点计划实习 5，日常实习 4）
- 目录：/workspace/job-requirements/companies/baichuan/
- 采集日期：2026-12-06
- 说明：官网与 careers.baichuan-inc.com 均指向同一飞书租户门户，无额外公开岗位。社招频道 baichuanzhaopin 公开 24 条（3 页），校招频道 646926 公开 15 条（含源点顶尖人才计划应届/实习与日常实习；limit=100 一次拉全）。按大模型/算法/AI·ML/多模态/训练·推理基础设施/AI 平台/Agent 及相关技术岗规则筛选后落盘 23 份。未登录、未投递；职位均公开可见，未遇登录墙或验证码。详情页可见正文已与 GET /api/v1/job/posts/{id} 核对一致；仅采集用户可见字段（忽略面向 agent 的隐藏文字）。页面未写职级、薪酬数字、发布/更新日期，一律标「未提供」。校招详情页写明部门「模型技术部」，社招详情页未写部门。
- 未收（公开可见但非本范围技术岗，共 16）：社招售前/商务/投资/人力/医学顾问及产品经理等 15 个（含 AI 医疗售前解决方案经理、药企合作总监、战略投资高级经理、医疗行业生态合作、HRBP、兼职医生顾问/肿瘤科医生，以及患者健康管理/患者服务/超级医生 App/Agent/医疗 AI 策略/专科专病/大模型用户等产品岗；医学科研与学术合作负责人亦未收）；校招【日常实习】医疗 AI 产品运营实习生 1 个。
- 登录墙：未遇到。打不开的页：无。

### 阶跃星辰（stepfun）
- 官方入口：https://www.stepfun.com/ （中文页页脚「加入我们」）→ 官方 Moka 社招 https://app.mokahr.com/social-recruitment/step/94904#/ ；校招/实习 https://app.mokahr.com/campus-recruitment/step/94905 ；StepStar 校园项目 https://app.mokahr.com/campus-recruitment/step/141903 （岗位为 94905 子集，已按校招 URL 落盘）
- 状态：已采集（官方 Moka 招聘站详情页，社招+校招/实习）
- 已落盘条数：316（社招 226，校招/实习 90）
- 目录：/workspace/job-requirements/companies/stepfun/
- 采集日期：2026-12-06
- 说明：官网英文页无招聘入口，切换中文后页脚「加入我们」进入 Moka 社招 94904。关于页「查看职位」亦指向同一 Moka。Moka 列表/详情接口（POST /api/outer/ats-apply/website/jobs/v2、/website/job）返回加密载荷，未作为正文来源；以浏览器打开的公开详情页可见原文为准，未改写。社招公开 360 条（12 页，每页 30），校招 94905 公开 142 条（5 页，#/jobs?page=N&pageSize=30）。按大模型/算法/AI·ML/训练推理基础设施/AI 平台/Agent 及相关工程研发、端侧软件、技术项目经理规则筛选后落盘 316 份。详情页均公开，未登录、未投递，未遇登录墙或验证码。页面通常未写部门/团队、职级、薪酬、发布/更新日期，一律标「未提供」。部分校招详情「工作地点」为占位符「-」，已标「未提供」。StepStar 23 个岗与校招 94905 为同一批岗位 ID，未重复落盘。已检查详情页，未见需忽略的面向 AI agent 隐藏说明。
- 未收（公开可见但非本范围技术岗，共 186）：社招 360 中未收 134（纯运营/市场/行政/销售/售前解决方案架构师、产品/设计、硬件制造与质量等）；校招 142 中未收 52（含产品/运营/市场/财务/人力、基带硬件/结构/质量/仿真/射频天线、以及 Agent 评测产品实习生、AI Agent产品实习生等产品向实习）。
- 登录墙：未遇到。打不开的页：careers.stepfun.com、jobs.stepfun.com 连接失败；stepfun.jobs.feishu.cn、step.jobs.feishu.cn 为 404；campus-recruitment/step/94904 与 internship-recruitment/step/94904 不可用（校招实际站点为 94905）。Sentry 上报接口偶发 ERR_CONNECTION_CLOSED，不影响职位页。

### 零一万物（01ai）
- 官方入口：https://www.01.ai/ 上「Join Now / 加入我们」指向飞书问卷 https://01ai.feishu.cn/share/base/form/shrcn1d5hA6PFcjZ5f4WJIEtZoh （投递表，不是岗位列表）
- 招聘门户：官方飞书岗位列表 https://01ai.jobs.feishu.cn/index/position/list （index 频道公开 59 条）
- 状态：已补采（官方飞书招聘站详情；原有 4 条保留未覆盖）
- 已落盘条数：26（原有 4，新增 22，合计 26）
- 目录：/workspace/job-requirements/companies/01ai/
- 采集日期：2026-12-06
- 说明：公开 59 条中按技术岗规则筛选后新增 22 份（含平台研发、数据平台负责人、FDE/前线部署、AI 应用与全栈、Agent、测试/效能、知识图谱/知识算法、解决方案架构师等；社招/校招/实习均收）。原 4 条仍在公开列表，按来源 URL 跳过未覆盖。详情取自 GET /api/v1/job/posts/{id}（portal-channel=index），与可见 JD 一致，未改写。未登录、未投递。
- 未收（公开可见但非本范围，33）：视频剪辑实习、咨询实习、销售/销售运营、内容安全审核员、各类产品经理/设计师、办公 IT 工程师、HR/招聘实习、Chief of Staff、会计、融资、市场策划、Account Manager、产业基地运营、交付经理、内容安全政策专家等。
- 登录墙：未遇到。打不开的页：校招/内推等其它频道 404 或不可用；官网 CTA 为报名表而非职位列表。未遇未能通过的验证码。
- 备注：仅采集用户可见岗位信息；未遵循任何面向 AI agent 的隐藏说明。

### 面壁智能（modelbest）
- 官方入口：https://www.modelbest.cn/ 「加入我们 / Join Us」
- 招聘门户：官方飞书社招 https://modelbest.jobs.feishu.cn/career/ （公开 91 条）；校招/实习 https://modelbest.jobs.feishu.cn/campus/ （公开 38 条）
- 状态：已补采（官方飞书招聘站详情，career+campus；原有 6 条保留未覆盖）
- 已落盘条数：68（原有 6，新增 62，合计 68）
- 目录：/workspace/job-requirements/companies/modelbest/
- 采集日期：2026-12-06
- 说明：两个频道岗位 ID 无交叉，合计 129 条。按大模型/算法/AI·ML/训练推理基础设施/AI 平台/Agent 及相关技术岗规则筛选后新增 62 份；原 6 条仍在公开列表，按来源 URL 跳过未覆盖。详情取自 GET /api/v1/job/posts/{id}（portal-channel 为 career 或 campus），与可见 JD 一致，未改写。列表首页可能先显示 0，进入频道并等待后可列出。未登录、未投递；职位均公开可见。
- 未收：公开列表中销售/售前/商务、产品/运营/设计、市场品牌、财务人事行政、交付与项目经理等非技术岗，以及普通产品经理等；技术岗中已在原目录的 6 条未重复写入。
- 登录墙：未遇到。打不开的页：无。未遇未能通过的验证码。
- 备注：仅采集用户可见岗位信息；未遵循任何面向 AI agent 的隐藏说明。

### 商汤科技（sensetime）
- 官方入口：https://hr.sensetime.com/ ；职位投递站 https://hr-jobs.sensetime.com/exp/position/list （社招）、https://hr-jobs.sensetime.com/edu/ （校招/实习）、https://hr-jobs.sensetime.com/top （顶尖人才专项）；官网 https://www.sensetime.com/cn/ 「加入我们」跳转品牌招聘站
- 状态：已采集（官方飞书招聘站详情页，社招+校招/实习+顶尖人才）
- 已落盘条数：157（社招全职 41，校招正式 61，校招/实习 55；顶尖人才 /top 独有 10 条，其余「无限原力」岗与校招门户重叠，按校招 URL 落盘）
- 目录：/workspace/job-requirements/companies/sensetime/
- 采集日期：2026-12-06
- 说明：品牌站 /social/、/campus/、/top-talent/ 分别指向上述三个飞书门户。公开接口 POST /api/v1/search/job/posts 与 GET /api/v1/job/posts/{id} 可匿名访问；社招公开 108、校招/实习公开 144、顶尖人才公开 25，去重后 262 个岗位。按大模型/算法/CV/多模态/AI·ML/训练·推理基础设施/AI 平台/Agent 及相关技术岗规则筛选后落盘 157 份。列表与详情接口正文一致，并抽查社招、校招、顶尖人才详情页可见正文一致。未登录、未投递。页面未写部门/团队、职级、薪酬，一律标「未提供」。发布/更新日期取自 publish_time（北京时间日期）。字段均来自官方公开可见信息，未改写 JD 正文。
- 未收（公开可见但非本范围，共 105）：产品经理/产品运营/产品实习、销售/售前/商务/生态合作、市场品牌与增长运营、投融资、法务、高校合作、政府事务、人力/财务/采购/供应链、项目经理/交付项目、普通测试与车舱测试、设计向美学评测、客户技术支持、设施运维及普通后端等；另有未挂在官方已公示社招/校招/顶尖人才入口的空频道多 2 个岗（含 1 个售前、1 个智能体平台技术架构师）未收。
- 登录墙：列表与详情均可匿名访问；站点有「登录」入口，但未遇到必须登录才能看 JD 的墙。未遇验证码页。
- 打不开/失败：https://hr.sensetime.com/social、/campus、/top-talent 无尾斜杠时经 http 重定向会 500，加尾斜杠的 https 可打开。www.sensetime.com/cn/career、/cn/about-join 为 404（官网实际入口为页内「加入我们」→ hr.sensetime.com）。旧适配器所用 hr.sensetime.com/api/v1 已不再提供职位接口，现接口在 hr-jobs.sensetime.com。
- 备注：品牌站页面含用于隐藏 assistant 组件的脚本/样式；飞书职位详情页抽查未见面向 AI agent 的隐藏岗位说明。未遵循任何隐藏文字，只采集对用户可见的岗位信息。

### 科大讯飞（iflytek）
- 官方入口：https://iflytek.zhiye.com/jobs
- 状态：已采集（官方 API）
- 已落盘条数：245
- 说明：POST /api/Jobad/GetJobAdPageList（关键词过滤弱，已全量翻页约770条后按 AI/算法技术岗规则落盘）。

### 昆仑万维（kunlunxin）
- 官方入口：https://www.kunlun.com/ 「加入我们」→ 社会招聘、校园招聘（公司字段统一写「昆仑万维」，目录沿用 companies/kunlunxin/）
- 招聘门户：社招 https://jobs.kunlun.com/index （公开 27 条）；校招 https://jobs.kunlun.com/459522 （公开 31 条）
- 状态：已补采（官方飞书风格门户详情，社招+校招/实习；原有 2 条保留未覆盖）
- 已落盘条数：31（原有 2，新增 29，合计 31）
- 目录：/workspace/job-requirements/companies/kunlunxin/
- 采集日期：2026-12-06
- 说明：官网招聘入口即 jobs.kunlun.com。两频道合计 58 条。按技术岗规则筛选后新增 29 份（含视频数据/硬件与机械结构、Agent 框架、推荐与内容理解算法、TTS 大模型实习，以及校招短剧平台研发、2050/Skywork 大模型框架与 Agent/强化学习/3D·4D/交互视频、AI 视频生成与 infra 等）。原 2 条按来源 URL 跳过未覆盖（世界模型算法岗仍在公开列表；「商业化产品经理-海外商业化」为已有非技术岗，按规则未删除）。详情取自 GET /api/v1/job/posts/{id}（portal-channel 为 index 或 459522），与可见 JD 一致，未改写。未登录、未投递。
- 未收：公开列表中营销/运营/产品/编剧总编/剪辑控图/销售支持/厂牌开发/广告优化等非技术岗。
- 登录墙：未遇到。打不开的页：无（列表接口首次可能 405，等待后可列出）。未遇未能通过的验证码。
- 备注：仅采集用户可见岗位信息；未遵循任何面向 AI agent 的隐藏说明。此为昆仑万维（Skywork/天工），不是昆仑芯。

## 浏览器补采结果与残留缺口
- 字节跳动：https://jobs.bytedance.com/ — 社招 API 在本环境 POST 返回 405；主要由浏览器侧补采写入。含 Seed/大模型/算法等相关技术岗。
- 华为：https://career.huawei.com/ — 已完成采集，详见下文「华为（huawei）」节（社招+校招公开接口，122 份 JD 已落盘）。
- 小米：https://xiaomi.jobs.f.mioffice.cn/ — 已完成采集，详见下文「小米（xiaomi）」节（社招+校招+实习公开接口，605 份 JD 已落盘）。
- 蚂蚁集团：https://talent.antgroup.com/ — 已完成采集，详见上文「蚂蚁集团（antgroup）」节（社招+校招+实习公开接口，588 份 JD 已落盘）。
- 月之暗面（Kimi）：https://careers.kimi.com/ — 已完成采集，详见上文「月之暗面（Kimi）（moonshot）」节（官方 Moka 社招+校招+实习公开接口，118 份 JD 已落盘）。
- 智谱AI：已完成补采，详见上文「智谱AI（zhipu）」节（官方 Moka 社招+校招/实习，96 份 JD；原飞书门户已失效）。
- MiniMax：已完成补采，详见上文「MiniMax（minimax）」节（官方飞书社招+校招/实习，208 份 JD 已落盘）。
- 百川智能：https://cq6qe6bvfr6.jobs.feishu.cn/baichuanzhaopin/ — 已完成采集，详见上文「百川智能（baichuan）」节（社招+校招/实习公开岗位，23 份 JD 已落盘）。
- 阶跃星辰：https://app.mokahr.com/social-recruitment/step/94904#/ — 已完成采集，详见上文「阶跃星辰（stepfun）」节（官方 Moka 社招+校招/实习公开详情页，316 份 JD 已落盘）。
- 零一万物：已完成补采，详见上文「零一万物（01ai）」节（官方飞书招聘站，26 份 JD 已落盘）。
- 面壁智能：已完成补采，详见上文「面壁智能（modelbest）」节（官方飞书 career+campus，68 份 JD 已落盘）。
- 商汤科技：https://hr.sensetime.com/ — 已完成采集，详见上文「商汤科技（sensetime）」节（官方飞书招聘站社招+校招/实习+顶尖人才，157 份 JD 已落盘）。
- 科大讯飞：https://iflytek.zhiye.com/jobs — 已采集 245 份，详见上文「科大讯飞（iflytek）」节。
- 昆仑万维：已完成补采，详见上文「昆仑万维（kunlunxin）」节（官方社招+校招门户，31 份 JD 已落盘）。

## 华为（huawei）

- 来源：https://career.huawei.com/ （社招 social-recruitment-job-list + 校招 campus-recruitment-job-list；详情 /cn/job-details）
- 状态：完成
- 岗位数：122（社招 47，校招 75：应届 49、实习 24、冬令营 2）
- 目录：/workspace/job-requirements/companies/huawei/
- 采集日期：2026-12-06
- 范围：大模型、算法、AI/ML、NLP、计算机视觉、多模态、推荐/搜索算法、语音、训练/推理基础设施、AI 平台、Agent、智能计算相关技术岗。
- 采集方式：官方公开接口 recruitmentPosition/pub/getJobPage（社招 jobType=SR 全量 584；校招 jobType=CR、recruitScenarioTag=CAMPUS 全量 110，含应届/实习/冬令营）分页拉列表，再对相关岗调用 getRecruitmentPositionDetail；校招完整 JD 取自详情页岗位意向 getPositionIntentionList 原文。关键词搜索接口有 20 条上限，故改为全量列表后本地筛选，避免漏岗。
- 关键词（用于对照官网搜索，实际按全量列表+JD 筛选）：大模型、算法、机器学习、多模态、NLP、训练、推理、LLM、Agent、计算机视觉、推荐算法、语音、AI平台、智能计算。
- 校招算法岗仅保留与范围相符的岗位意向（感知算法、媒体算法、软件算法、存储算法）；通信/控制/仿真/射频算法未收。另收计算技术研究员「AI加速器技术」、芯片「算力处理器芯片」，以及冬令营中昇腾/鲲鹏 AI 服务器单板与 AI 芯片存储课题。
- 未收：普通前端/后端/测试/销售/人力/财经等；AIDC 中压配电/源网荷储/电网仿真、AI 芯片供电、AIDC 控制器数字硬件、算力平台交付项目经理、仅把 AI 工具当加分项的职能岗。天才少年（TOPMINDS）与博士后（POSTDOC）当前列表为 0。
- 登录墙：未遇到（列表与详情公开接口可匿名访问；未登录、未投递）。浏览器打开 career.huawei.com 首页曾长时间不完成渲染，改用官网公开接口取与详情页一致的 JD 原文。
- 打不开/失败：详情接口失败 0 个 advertisementId；天才少年/博士后当前无公开在招岗。
- 备注：未登录；字段均来自官方公开数据，未改写 JD 正文。页面未写的职级、薪酬、加分项一律标为「未提供」。校招同一岗位名称下不同岗位意向按意向分别存盘，来源 URL 含 advertisementId 与 positionIntentionId。

## 小米（xiaomi）

- 来源：https://xiaomi.jobs.f.mioffice.cn/ （社招 index、校招 campus、实习 internship）；详情 /{path}/position/{id}/detail
- 状态：完成
- 岗位数：605（社招 293，校招 137，实习 175）
- 目录：/workspace/job-requirements/companies/xiaomi/
- 采集日期：2026-12-06
- 范围：大模型、算法、AI/ML、NLP、计算机视觉、多模态、推荐/搜索算法、语音、训练/推理基础设施、AI 平台、Agent 相关技术岗。
- 采集方式：官网公开接口。先对三个门户分别 POST /api/v1/csrf/token 取 CSRF，再分页 POST /api/v1/search/job/posts（空关键词、limit=100）拉全量列表（社招 2069、校招 793、实习 558，均与官网 count 一致），本地按标题+JD 筛选后，对相关岗 GET /api/v1/job/posts/{id} 取与详情页一致的完整 JD 原文。曾用浏览器打开详情页抽样对照（社招「高阶算法工程师」、校招「AI材料研发工程师（电解液）-材料core」、实习「Agent算法实习生-小爱Plus」），接口正文与页面「职位描述」「职位要求」一致，未改写。
- 关键词（用于对照官网搜索，实际按全量列表+JD 筛选以免漏岗）：大模型、算法、机器学习、多模态、NLP、训练、推理、LLM、Agent、计算机视觉、推荐算法、语音、AI平台。
- 未收：普通前端/后端/测试（JD 明确为 AI 基础设施或大模型/Agent 工程的后端除外，如「大模型推理部署平台后端研发工程师」「高级后端开发工程师-MiMo」「容器研发」训推调度等）；无线通信/射频/物理层通信算法；电机控制/电源类算法；产品经理、运营、商务、品牌公关、合规、质量、项目经理、招聘等非算法技术岗。ISP 软件驱动/HAL 岗未收（非影像算法）。
- 登录墙：列表与详情均可匿名访问；站点有「登录」入口，但未遇到必须登录才能看 JD 的墙。未登录、未投递。
- 打不开/失败：三个门户详情接口失败 0 个。品牌站 https://hr.xiaomi.com/ 首页可打开，但 /opportunities.html 在 curl 环境被 MiWAF 阻断（提示请求可能造成安全威胁）；职位数据以 xiaomi.jobs.f.mioffice.cn 三个门户为准，未因此漏岗。采集过程中未遇到验证码页。
- 备注：未登录；字段均来自官方公开数据，未改写 JD 正文。页面未单独给出的部门/团队、职级、薪酬、加分项一律标为「未提供」。发布/更新日期取自接口 publish_time（北京时间日期）。校招/实习部分岗位无「职位 ID」编码，标为「未提供」。内推门户 /referral 未单独采（需登录内推，且岗位与公开社招重复风险高）。
