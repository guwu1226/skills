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

def add_h3(doc, text):
    h3 = doc.add_heading('', 3)
    run = h3.add_run(text)
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    return h3

def add_bold_para(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    return p

# 标题
add_title(doc, '凝心聚力 规范同行 守护成长')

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
doc.add_paragraph('春风送暖，万象更新。我们又迎来了一个新的学期。首先，我代表学校向全体教职工致以新学期的诚挚问候，感谢各位老师在假期中的辛勤付出和对学校工作的大力支持。')
doc.add_paragraph('今天的会议，我想和大家分享三个方面的内容：学生行为规范怎么抓、校园安全怎么做、教育惩戒怎么用。重点不是讲"要求"，而是和大家一起探讨"方法"——如何把这些工作落到实处，让我们的教育更有效、让管理更轻松。')

# 第一部分
add_h1(doc, '一、学生行为规范：从"管"到"导"')
doc.add_paragraph('行为规范的本质不是约束，而是帮助学生养成好习惯。根据学校制定的学生行为规范，学生应当遵守以下基本要求：尊敬师长、团结同学、礼貌待人；按时到校，不迟到、不早退、不旷课；上课专心听讲，认真完成作业；遵守课堂纪律，不扰乱教学秩序；爱护公物，保护校园环境；诚实守信，不作弊、不撒谎；不打架斗殴，不欺凌同学；不携带手机进入教学区域；不携带管制刀具、易燃易爆等危险物品进入校园；仪表端庄，穿着校服，不留怪异发型。')
doc.add_paragraph('这些是基本要求，但怎么让学生真正做到？我分享一些具体的方法。')

add_h2(doc, '（一）纪律与卫生：抓常规、重细节、讲方法')

add_h3(doc, '1. 课堂纪律怎么抓？')
add_bold_para(doc, '方法一：建立课堂信号——"倒计时"')
doc.add_paragraph('很多老师上课喊"安静"，喊好几遍学生才静下来。试试这个方法：老师说"3——2——1——"（语速放慢，声音清晰），学生听到后立刻停止说话，坐好看着老师。开学第一周每天练习3-5次，形成习惯。倒计时给学生一个明确的"收尾时间"，比突然喊"安静"更容易接受。')

add_bold_para(doc, '方法二：正向激励优先')
doc.add_paragraph('原来的说法"张三，别说话了！"换成"我注意到王五一直在认真听讲，很好"。原来的说法"李四，又走神！"换成"这一排同学坐得很端正，注意力很集中"。为什么更有效？被表扬的继续保持，没被表扬的想被表扬，走神的学生听到后自然会回过神来。')

add_bold_para(doc, '方法三：座位安排有讲究')
doc.add_paragraph('把爱说话的两个学生分开，把注意力不集中的学生安排在靠前、靠中间的位置，每个月调整一次座位。')

add_h3(doc, '2. 课间秩序怎么管？')
doc.add_paragraph('• 课间多走动：课间10分钟到走廊走一圈，你的存在本身就是管理')
doc.add_paragraph('• 提前2分钟候课：上课铃响前站在教室门口，学生自然会收心')
doc.add_paragraph('• 发现矛盾苗头及时处理：看到两个学生吵架，立刻把他们分开，分别单独谈话')
doc.add_paragraph('话术："我刚才看到你和小明好像有点不愉快，能跟我说说发生什么了吗？你现在可能很生气，这很正常。但你想想，如果动手打起来，会是什么后果？"')

add_h3(doc, '3. 考勤怎么抓才有效？')
doc.add_paragraph('• 设立"考勤员"：每天早读前、下午第一节课前清点人数，发现有人没来立刻报告班主任')
doc.add_paragraph('• 缺勤必联系：第一时间打电话给家长。可能学生只是睡过头，一个电话就能解决；如果真的出事了，早一分钟知道就多一分安全')
doc.add_paragraph('• 经常迟到的学生要找原因：是起不来？路上堵车？家里有事？还是对学校有抵触？')
doc.add_paragraph('联系家长的话术："您好，我是XX的班主任。今天XX没来学校，我想确认一下是什么情况？"')

add_h3(doc, '4. 卫生方面，关键是习惯养成')
doc.add_paragraph('• 责任到人：把教室分成若干区域，每个区域指定一个负责人')
doc.add_paragraph('• 每天固定时间检查：早读前5分钟、放学前5分钟')
doc.add_paragraph('• 榜样示范：每周评选"整洁之星"')
doc.add_paragraph('• 老师以身作则：讲台整洁、物品摆放有序')

add_h2(doc, '（二）网络暴力：预防为主、发现要早、处理要稳')

add_h3(doc, '1. 怎么预防？')
add_bold_para(doc, '开学第一周开主题班会：')
doc.add_paragraph('1. 引入话题："你们有没有在网上看到过有人说别人的坏话？"')
doc.add_paragraph('2. 案例分析：播放一个网暴的真实案例')
doc.add_paragraph('3. 换位思考："如果你是被欺负的人，你会是什么感受？"')
doc.add_paragraph('4. 讨论规则：全班一起制定"班级网络行为公约"')
doc.add_paragraph('告诉学生：网络不是法外之地。传播他人隐私要赔偿，编造谣言可能构成诽谤罪。')

add_h3(doc, '2. 怎么发现？')
add_bold_para(doc, '需要警惕的信号：')
doc.add_paragraph('• 学生突然变得沉默寡言——可能在遭受网暴')
doc.add_paragraph('• 成绩突然下降——可能有心理压力')
doc.add_paragraph('• 不愿意来学校——可能在逃避什么')
doc.add_paragraph('建立信任渠道：开学初就告诉学生"如果你被欺负了，可以来找我。我会帮你，不会到处说。"')

add_h3(doc, '3. 发现后怎么处理？')
doc.add_paragraph('1. 先安抚受害者："我知道你现在很难过，这不是你的错。我会帮你处理。"')
doc.add_paragraph('2. 分别谈话：不要当众处理')
doc.add_paragraph('3. 通知家长：让家长知道发生了什么')
doc.add_paragraph('4. 保留证据：截图、保存聊天记录')
doc.add_paragraph('5. 跟进后续：持续关注双方状态')

add_h2(doc, '（三）手机管理：疏堵结合、家校协同')
doc.add_paragraph('开学第一周就明确规则：学生原则上不带手机入校；确需带手机须家长书面申请；入校后手机统一交班主任保管；发现私藏手机第一次警告，第二次通报家长，第三次纪律处分。')
doc.add_paragraph('设置"手机保管箱"：早读时学生把手机放入箱子，班主任锁好，放学时领取。')
doc.add_paragraph('学生偷偷玩手机不要当众处理，课后单独谈话，和学生约定改进计划。')

add_h2(doc, '（四）发挥学生力量：培养"小助手"')
doc.add_paragraph('校园领航员怎么培养？选人看三点：责任心、威信、公正。培训内容：职责是什么、可以做什么、不能做什么。定期交流：每周开一次短会。适当激励：优秀领航员表彰。')

# 第二部分
add_h1(doc, '二、校园安全：重在预防、贵在细节')

add_h2(doc, '（一）班主任怎么做')
add_bold_para(doc, '开学第一周的安全工作清单：')
doc.add_paragraph('• 第一天上午：核对到校情况，未到学生立即联系家长')
doc.add_paragraph('• 第一天下午：安全第一课（交通、消防、防欺凌、防溺水、用电、食品、心理健康）')
doc.add_paragraph('• 前三天：教室安全检查（门窗、插座、桌椅、消防器材）')
doc.add_paragraph('• 前三天：违禁物品清查（刀具、打火机、尖锐器物、易燃易爆品、电子烟）')
doc.add_paragraph('• 第一周：排查矛盾纠纷')

add_bold_para(doc, '日常安全工作：')
doc.add_paragraph('• 每天：晨午检、放学检查')
doc.add_paragraph('• 每周：周五放学前提醒周末安全事项')
doc.add_paragraph('• 发现问题即时上报：设施隐患→后勤处，学生矛盾→德育处')

add_h2(doc, '（二）任课老师怎么做')
doc.add_paragraph('"一岗双责"：上课前清点人数，课堂上关注学生状态，实验课体育课操作规范讲清楚，不脱岗不空堂。')
doc.add_paragraph('处理流程：发现异常 → 先确保安全 → 了解情况 → 能处理的处理 → 处理不了的上报')

add_h2(doc, '（三）各部门怎么配合')
doc.add_paragraph('• 教导处：统筹落实安全教育第一课')
doc.add_paragraph('• 德育处：牵头校园欺凌专项治理，公布举报方式')
doc.add_paragraph('• 后勤处：校舍全域排查，用电线路、消防设施全面检修')
doc.add_paragraph('• 门卫：严格入校管理，校园24小时巡逻')

# 第三部分
add_h1(doc, '三、教育惩戒：用好尺子、守住底线')

add_h2(doc, '（一）什么是教育惩戒')
doc.add_paragraph('教育惩戒是指学校、教师基于教育目的，对违规违纪学生进行管理、训导或矫治，促使学生认识错误、改正错误的教育行为。三个关键词：教育目的、违规违纪、改正错误。')

add_h2(doc, '（二）什么情况可以用惩戒')
doc.add_paragraph('故意不完成教学任务、扰乱课堂秩序、打架斗殴欺凌同学、言行失范、损坏公物、携带手机不听劝阻、考试作弊、旷课逃学、其他违反校规校纪的行为。')

add_h2(doc, '（三）惩戒怎么选')
add_bold_para(doc, '一般惩戒（教师当场实施）：')
doc.add_paragraph('点名批评（点到为止）、责令赔礼道歉做检讨、适当增加运动要求、适当增加学习要求、承担校内服务、站立面壁思过（不超过一节课）、课后教导（不超过一课时）、暂停参加外出活动。')

add_bold_para(doc, '较重惩戒（学校实施）：')
doc.add_paragraph('学校负责人予以训导、承担校内服务、暂停参加外出活动、隔离反省（不超过半天）、心理健康教师辅导干预。')

add_bold_para(doc, '严重惩戒（纪律处分）：')
doc.add_paragraph('警告、严重警告、记过、留校察看；校内公益服务；专门心理辅导；改变教育环境（不超过一周）。')

add_h2(doc, '（四）惩戒时要注意什么')

add_bold_para(doc, '四个"要"：')
doc.add_paragraph('1. 要说明原因："你刚才在课堂上大声说话，影响了其他同学学习，所以我要让你站起来反省。"')
doc.add_paragraph('2. 要听取申辩："你有什么想说的吗？"——不得因申辩而加重惩戒')
doc.add_paragraph('3. 要关注效果：惩戒后观察学生有没有认识错误')
doc.add_paragraph('4. 要及时记录：填写《教育惩戒记录表》，保存不少于三年')

add_bold_para(doc, '四个"不要"——绝对禁止：')
doc.add_paragraph('1. 不要体罚：击打、刺扎、推搡、罚跪、罚站超时、烈日下罚站')
doc.add_paragraph('2. 不要侮辱：骂人、起外号、当众羞辱、讽刺挖苦')
doc.add_paragraph('3. 不要连坐：一个人犯错惩罚全班')
doc.add_paragraph('4. 不要因成绩惩戒：成绩差不是违纪')
doc.add_paragraph('其他禁止行为：选择性惩戒、指派学生惩戒、侵害财产')

add_h2(doc, '（五）遇到棘手情况怎么办')

add_bold_para(doc, '学生不服管：')
doc.add_paragraph('• 冷处理：先让双方冷静，不要在气头上做决定')
doc.add_paragraph('• 换人谈：换个老师可能效果更好')
doc.add_paragraph('• 请家长：让家长参与教育')
doc.add_paragraph('• 记录在案：保留处理过程记录')
doc.add_paragraph('紧急情况：学生扰乱课堂影响他人的，可将学生带离教学现场。学生突发疾病或意外的，立即急救、通知家长、报告学校，紧急时拨打120、110。')

add_bold_para(doc, '家长不理解：')
doc.add_paragraph('• 耐心解释：说清学生违纪事实')
doc.add_paragraph('• 展示证据：有记录、有证人')
doc.add_paragraph('• 换位思考："我理解您心疼孩子，但如果不处理，对他是不负责任的"')
doc.add_paragraph('• 寻求支持：请德育处介入协调')
doc.add_paragraph('学校保障：教师正当实施教育惩戒，因意外因素导致学生人身伤害的，学校依法承担责任。')

add_h2(doc, '（六）申诉渠道')
doc.add_paragraph('家长对惩戒有异议，可通过以下渠道：与教师沟通、与班主任沟通、向德育处反映、向学生申诉委员会申诉（15日内）、向上级教育行政部门申诉。家长不得采取辱骂、恐吓、威胁、殴打教师等不当方式表达异议。')

# 第四部分
add_h1(doc, '四、家校协同')
add_bold_para(doc, '班主任要做到：')
doc.add_paragraph('• 每学期至少与每位家长进行一次面对面沟通或家访')
doc.add_paragraph('• 对有不良行为的学生，与家长共同制定教育转化方案')
doc.add_paragraph('• 对单亲家庭、留守儿童等特殊群体学生，给予更多关注')
doc.add_paragraph('• 定期召开家长会，通报学生在校表现')

# 结语
add_h1(doc, '五、结语')
doc.add_paragraph('各位老师，今天分享的这些内容，都来自学校制定的规范和细则，也结合了一些实践中的经验。')

add_bold_para(doc, '行为规范的落地，关键是：')
doc.add_paragraph('• 把"管"变成"导"——教学生自我管理')
doc.add_paragraph('• 把"要求"变成"方法"——告诉学生具体怎么做')
doc.add_paragraph('• 把"一个人"变成"一群人"——发挥学生骨干的作用')
doc.add_paragraph('• 把"一阵风"变成"常态化"——每天坚持比突击检查有效')

add_bold_para(doc, '安全工作的关键，是：')
doc.add_paragraph('• 把工作做在前面——预防比处理重要')
doc.add_paragraph('• 把细节做到位——事故往往出在细节')
doc.add_paragraph('• 把责任落到人——人人有事做、事事有人管')

add_bold_para(doc, '教育惩戒的关键，是：')
doc.add_paragraph('• 用在当用处——该管的时候要管')
doc.add_paragraph('• 用在适度处——过犹不及')
doc.add_paragraph('• 用在爱护处——惩戒是为了教育，不是为了惩罚')
doc.add_paragraph('• 用在规范处——程序要对、记录要全')

doc.add_paragraph('新学期，新开始。希望这些方法能帮助大家把工作做得更轻松、更有效。如果遇到问题，随时可以交流，我们一起想办法。')

doc.add_paragraph('教育工作是良心活，也是技术活。我们面对的是一个个鲜活的生命，每一个学生都值得我们用心对待。让我们一起努力，用专业的方法、用心的态度，把每一项工作都做实、做细、做好。')

doc.add_paragraph()
p = doc.add_paragraph('祝愿各位老师在新学期工作顺利、身体健康、万事如意！')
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
