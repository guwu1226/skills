# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
from docx.shared import Pt, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

# 创建文档
doc = Document()

# 设置默认字体
style = doc.styles['Normal']
style.font.name = '宋体'
style._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
style.font.size = Pt(12)

def add_title(doc, text, font_name='黑体', font_size=22):
    title = doc.add_heading('', 0)
    run = title.add_run(text)
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    run.font.size = Pt(font_size)
    run.font.bold = True
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return title

def add_h1(doc, text):
    h1 = doc.add_heading('', 1)
    run = h1.add_run(text)
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    return h1

def add_h2(doc, text):
    h2 = doc.add_heading('', 2)
    run = h2.add_run(text)
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    return h2

def add_bold_para(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    return p

# 标题
add_title(doc, '严守规范 强化安全 依法惩戒 护航成长')

# 副标题
subtitle = doc.add_paragraph()
run = subtitle.add_run('——赤峰二中和美分校2026年春季开学教职工大会讲话稿')
run.font.name = '楷体'
run._element.rPr.rFonts.set(qn('w:eastAsia'), '楷体')
run.font.size = Pt(16)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()

# 开场白
doc.add_paragraph('各位老师、同志们：')
doc.add_paragraph('大家新学期好！')
doc.add_paragraph('春风送暖，万象更新。在这个充满希望的季节，我们迎来了2026年春季新学期。首先，我代表学校向全体教职工致以新学期的诚挚问候，感谢大家在假期中的辛勤付出和对学校工作的大力支持。')
doc.add_paragraph('今天的会议，我将围绕学生行为规范、校园安全工作和教育惩戒细则三个方面，与大家共同学习、明确要求、部署工作。')

# 第一部分
add_h1(doc, '一、严守行为规范，涵养优良校风')
doc.add_paragraph('本学期，学校在延续原有学生行为规范的基础上，结合当前学生成长特点和社会发展要求，对学生行为规范进行了补充、细化和强化。希望全体教师认真领会、严格执行。')

add_h2(doc, '（一）持续夯实纪律与卫生底线')
add_bold_para(doc, '纪律是校园的生命线，卫生是文明的晴雨表。')
doc.add_paragraph('本学期，我们要继续把纪律和卫生作为学生管理的基础性工作来抓，做到标准不降、力度不减。')

doc.add_paragraph('纪律方面重点强化五个方面：')
doc.add_paragraph('一是课堂纪律。课堂是学生学习的主阵地，良好的课堂秩序是提高教学效率的前提。要求学生专心听讲、积极思考，不交头接耳、不做与学习无关的事。各位任课教师要加强课堂管理，对违纪行为及时纠正，不能放任不管。')
doc.add_paragraph('二是课间秩序。课间是学生休息调整的时间，但也要文明有序。要求学生文明休息，不大声喧哗、不追逐打闹、不做危险游戏。特别是楼道、楼梯等区域，要杜绝奔跑推搡现象，防止意外事故发生。')
doc.add_paragraph('三是考勤纪律。要求学生严格遵守作息时间，不迟到、不早退、不无故旷课。班主任要做好考勤记录，对缺勤学生要及时联系家长，查明原因。对于经常迟到早退的学生，要加强教育引导。')
doc.add_paragraph('四是集会纪律。升旗仪式、集会活动是学校重要的集体活动，体现着学校的精神风貌。要求学生做到快、静、齐，尊重他人，遵守秩序。班主任要全程跟班，维持秩序。')
doc.add_paragraph('五是仪容仪表。要求学生穿着校服，不留怪异发型，仪表端庄大方。对于仪容仪表不符合要求的学生，班主任要及时谈话教育，督促整改。')
doc.add_paragraph('卫生方面，坚持"人人有责、处处干净、时时整洁"的原则，强化教室卫生、公共区域卫生、个人卫生管理。各位班主任要督促学生做到桌面整齐、地面干净、垃圾入桶，不乱扔纸屑、不随地吐痰、不破坏公物、不刻画墙壁。')

add_h2(doc, '（二）坚决整治网络暴力，净化网络空间')
doc.add_paragraph('随着互联网和智能手机的普及，网络已成为学生学习生活的重要空间。但利用网络辱骂同学、传播侮辱性图片视频、恶意造谣传谣等网络暴力现象时有发生。这些行为给被伤害的同学带来巨大心理压力，严重违背同学情谊，违反校规校纪，触碰道德与法律底线。')
add_bold_para(doc, '本学期，学校将把预防和治理校园网络暴力作为行为规范管理的重中之重。')
add_bold_para(doc, '明确"四个严禁"：')
doc.add_paragraph('1. 严禁利用微信、QQ、短视频、群聊等网络平台辱骂、嘲讽、攻击他人。')
doc.add_paragraph('2. 严禁未经同意，拍摄、编辑、传播同学的隐私照片、尴尬视频、恶搞图片。')
doc.add_paragraph('3. 严禁在网络上造谣、传谣、恶意抹黑、煽动对立。')
doc.add_paragraph('4. 不围观、不起哄、不参与、不转发不良信息。')
doc.add_paragraph('处理措施：一旦发现网络暴力行为，学校将严肃调查处理。情节较轻的，给予批评教育；情节较重的，给予纪律处分，并通报家长；情节严重、造成恶劣影响的，将依法依规移交相关部门处理。')

add_h2(doc, '（三）严格规范手机管理，引导学生科学用机')
add_bold_para(doc, '手机是工具，不是玩具。')
doc.add_paragraph('这个道理我们要反复向学生强调。当前，部分学生存在沉迷手机游戏、刷短视频、熬夜玩手机等问题，严重影响了学习效率和身心健康。')
add_bold_para(doc, '本学期，学校进一步强化手机管理：')
doc.add_paragraph('• 严禁学生将手机带入课堂，不在教学时间使用手机')
doc.add_paragraph('• 不沉迷手机游戏、短视频，不熬夜玩手机')
doc.add_paragraph('• 不通过手机浏览不良信息、不参与网络骂战')
doc.add_paragraph('• 不随意添加陌生好友、不进行网络打赏')
doc.add_paragraph('管理措施：学生确需携带手机入校的，必须经家长同意并向班主任报备；入校后手机统一上交班主任保管，放学后取回；发现学生违规使用手机，第一次批评教育，第二次通报家长，第三次给予纪律处分。各位班主任要通过家长会、班级群等方式，与家长形成合力，共同引导学生科学用机、文明用机。')

add_h2(doc, '（四）发挥校园领航员示范作用，共建文明校风')
doc.add_paragraph('校园领航员是校风建设的骨干力量。本学期明确其职责：带头遵守行为规范，在纪律、卫生、文明礼貌等方面做出表率；主动参与秩序维护，及时劝阻不文明行为；关心帮助同学，传递正能量；积极参与志愿服务和纪律监督工作。各位班主任要充分发挥他们的作用。')

# 第二部分
add_h1(doc, '二、筑牢安全防线，守护校园平安')
doc.add_paragraph('安全工作重于泰山。新学期伊始，我们必须把安全工作放在首位，确保校园平安稳定。')

add_h2(doc, '（一）班主任安全工作要点')
doc.add_paragraph('班主任是班级安全的第一责任人，对班级安全工作负总责。请各位班主任重点落实以下七项工作：')
add_bold_para(doc, '1. 上好开学安全第一课')
doc.add_paragraph('开学第一周，各班必须召开安全教育主题班会，覆盖交通安全、消防安全、防欺凌、防溺水、用电安全、食品安全、心理健康等内容。安全教育要做到有计划、有教案、有记录、全覆盖。')
add_bold_para(doc, '2. 开展返校安全排查')
doc.add_paragraph('开学第一时间，逐一清点到校人数，做好考勤记录。未按时返校的学生，立即联系家长，了解原因。发现异常情况，及时上报德育处。')
add_bold_para(doc, '3. 开展教室安全自查')
doc.add_paragraph('组织学生对教室进行全面安全检查，包括门窗玻璃、电源插座、多媒体设备、桌椅、消防器材等。发现隐患，即时上报后勤处维修。')
add_bold_para(doc, '4. 严查违禁物品')
doc.add_paragraph('开学第一周，各班要开展违禁物品清查，包括刀具、打火机、尖锐器物、易燃易爆品、电子烟等。清查出的违禁物品要统一收缴登记，并通知家长。')
add_bold_para(doc, '5. 落实日常管理')
doc.add_paragraph('做好晨午检与考勤，关注学生情绪状态，排查学生之间的矛盾纠纷，严防欺凌事件发生。')
add_bold_para(doc, '6. 强化点位值守')
doc.add_paragraph('课间、午休、放学时段要加强巡查，确保上下楼梯靠右行、不推挤、防踩踏。')
add_bold_para(doc, '7. 做好家校沟通')
doc.add_paragraph('通过班级群、电话等方式，定期推送安全提醒，明确家校协同责任。')

add_h2(doc, '（二）全体教职工安全要求')
doc.add_paragraph('各位老师要牢记"一岗双责"，既要做好教育教学工作，也要承担安全管理责任。')
doc.add_paragraph('1. 课堂与活动全程看护：上课期间，教师不得离开教室；组织活动时，要全程在场监管。坚决杜绝脱岗、空堂现象。')
doc.add_paragraph('2. 发现问题及时处置上报：发现学生异常行为、设施隐患、外来人员可疑情况，第一时间处置与上报。')
doc.add_paragraph('3. 规范用电安全：下班前，务必关闭教室、办公室所有电源、门窗。')
doc.add_paragraph('4. 掌握应急技能：熟悉应急疏散路线，掌握灭火器、消防栓基本使用方法。')
add_bold_para(doc, '5. 严禁体罚与变相体罚：这是底线，也是红线。任何形式的体罚都是不允许的。')
doc.add_paragraph('6. 关注学生心理健康：关注学生的心理状态，做好冲突预警与干预。')

add_h2(doc, '（三）各部门安全职责')
doc.add_paragraph('• 教导处：统筹落实开学安全教育第一课，强化课堂教学、体育课、实验课安全管理，将各类安全教育纳入学期计划。')
doc.add_paragraph('• 德育处：牵头校园欺凌专项治理，开展排查、教育、台账管理，公布举报方式，畅通学生求助渠道。')
doc.add_paragraph('• 后勤处：开学前完成校舍全域排查，包括墙体、屋面、楼梯、护栏、门窗、体育器材等；全面检修用电线路、消防设施、饮水设备。')
doc.add_paragraph('• 门卫：严格入校管理，外来人员必登记、必核实、必安检，学生无假条不外出；校园24小时巡逻，确保安防设施正常使用。')

# 第三部分
add_h1(doc, '三、依法依规惩戒，保护师生权益')
doc.add_paragraph('《赤峰二中和美分校教育惩戒实施细则》已经制定完成，这是我校依法治校的重要举措。希望全体教师认真学习、规范执行。')

add_h2(doc, '（一）什么是教育惩戒')
doc.add_paragraph('教育惩戒是指学校、教师基于教育目的，对违规违纪学生进行管理、训导或者以规定方式予以矫治，促使学生引以为戒、认识和改正错误的教育行为。')
add_bold_para(doc, '理解三个关键词：')
doc.add_paragraph('• 教育目的：惩戒不是为了惩罚而惩罚，而是为了教育')
doc.add_paragraph('• 违规违纪：惩戒的对象是有违纪行为的学生')
doc.add_paragraph('• 改正错误：惩戒的目的是让学生认识错误、改正错误')

add_h2(doc, '（二）惩戒的四个原则')
doc.add_paragraph('1. 教育性原则：以教育引导学生认识错误、改正错误为目的，坚持育人为本，注重育人效果。')
doc.add_paragraph('2. 适切性原则：根据学生的年龄特点、认知水平、过错性质、情节轻重选择适当措施，确保惩戒与学生过错程度相适应。')
doc.add_paragraph('3. 多样性原则：惩戒方式灵活多样，根据实际情况选择适当方式，不突破法律法规底线。')
doc.add_paragraph('4. 合法性原则：符合法律法规规定，遵循法定程序，尊重学生基本权利和人格尊严。')

add_h2(doc, '（三）惩戒措施分类')
add_bold_para(doc, '一般惩戒（教师当场实施）：')
doc.add_paragraph('适用于违规违纪情节较为轻微的学生，教师可以在课堂教学、日常管理中当场实施。包括：点名批评、责令赔礼道歉或做书面检讨、适当增加运动或学习要求、承担校内服务、站立或面壁思过（不超过一节课）、课后教导（不超过一个课时）、适当暂停参加外出集体活动等。')

add_bold_para(doc, '较重惩戒（学校实施）：')
doc.add_paragraph('适用于违反校规校纪、情节较重或经现场教育惩戒仍不改正的学生。包括：由学校负责人予以训导、承担校内服务、暂停参加外出活动、心理健康辅导干预、给予警告/严重警告/记过/留校察看等纪律处分。实施较重惩戒，应当事先告知家长。')

add_h2(doc, '（四）绝对禁止的行为')
doc.add_paragraph('各位老师必须牢记，以下行为是绝对禁止的，任何情况下都不能实施：')
doc.add_paragraph('1. 以击打、刺扎、推搡等方式直接造成身体痛苦——这是体罚，是违法的')
doc.add_paragraph('2. 超过正常限度的罚站、反复抄写、烈日下站立等体罚行为')
doc.add_paragraph('3. 打骂或以带有歧视、侮辱、恐吓、贬损等方式的言行侵犯学生人格尊严')
doc.add_paragraph('4. 因个人或少数人违规违纪而惩罚全体学生——连坐式惩罚是不公平的')
doc.add_paragraph('5. 因学业成绩而教育惩戒学生——成绩不好不是违纪')
doc.add_paragraph('6. 因个人情绪、好恶实施选择性惩戒——惩戒要公平公正')
doc.add_paragraph('7. 指派学生对其他学生实施惩戒——惩戒权在教师和学校')
doc.add_paragraph('8. 侵害学生财产权利——如损坏学生财物、罚款、没收财物不归还')

add_h2(doc, '（五）程序要求')
doc.add_paragraph('程序正义是实体正义的保障。实施教育惩戒，必须遵循法定程序：')
doc.add_paragraph('• 当场实施惩戒：应当告知学生惩戒的原因和目的，让学生明白为什么被惩戒，给学生申辩的机会')
doc.add_paragraph('• 实施较重惩戒：事先告知学生和家长惩戒的原因、依据、措施及申诉权利，充分听取陈述和申辩，不得因申辩而加重惩戒')
doc.add_paragraph('• 惩戒记录：实施惩戒后，及时填写《教育惩戒记录表》，记录学生信息、违规事实、惩戒措施、家长沟通情况等，报德育处备案，保存期限不少于三年')

# 结语
add_h1(doc, '四、结语')
doc.add_paragraph('各位老师，学生行为规范、校园安全工作、教育惩戒细则，这三项工作紧密相连、相互支撑：')
doc.add_paragraph('• 行为规范是基础，培养学生良好习惯，提升综合素养')
doc.add_paragraph('• 安全工作是底线，守护师生生命财产安全，维护校园稳定')
doc.add_paragraph('• 教育惩戒是保障，维护教育教学秩序，促进学生健康成长')

add_bold_para(doc, '新学期，新起点，新要求。希望全体教师：')
doc.add_paragraph('• 守好责任田：各司其职、各负其责，把本职工作做细做实。每一位老师都是学校安全的第一责任人，都是学生成长的引路人。')
doc.add_paragraph('• 织密安全网：时刻绷紧安全这根弦，发现问题及时处理上报。安全无小事，防患于未然。')
doc.add_paragraph('• 用好惩戒权：依法依规、合理适度，既不滥用也不弃用。该管的要管，但要管得有法有度。')
doc.add_paragraph('• 传递正能量：以身作则、言传身教，做学生健康成长的引路人。我们的一言一行，都在潜移默化地影响着学生。')

doc.add_paragraph('各位老师，让我们携手同心，以高度的责任感和使命感，共同打造安全、和谐、文明、向上的校园环境，为每一位学生的健康成长保驾护航！')

doc.add_paragraph()
p = doc.add_paragraph('祝愿各位老师在新学期工作顺利、身体健康！')
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()
p = doc.add_paragraph('谢谢大家！')
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()
doc.add_paragraph()

# 落款
p = doc.add_paragraph('赤峰二中和美分校')
p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p = doc.add_paragraph('2026年2月28日')
p.alignment = WD_ALIGN_PARAGRAPH.RIGHT

# 保存文档
doc.save(r'E:/CC-Projects/docs/2026春季开学教职工大会讲话稿.docx')
print('Word 文档已生成')
