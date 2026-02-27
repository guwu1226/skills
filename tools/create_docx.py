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
doc.add_paragraph('春风送暖，万象更新。我们又迎来了一个新的学期。首先，感谢各位老师在假期中的付出，也感谢大家对学校工作的支持。')
doc.add_paragraph('今天的会议，我想和大家分享三个方面的内容：学生行为规范怎么抓、校园安全怎么做、教育惩戒怎么用。重点不是讲"要求"，而是和大家一起探讨"方法"——如何把这些工作落到实处，让我们的教育更有效、让管理更轻松。')

# 第一部分
add_h1(doc, '一、学生行为规范：从"管"到"导"')
doc.add_paragraph('行为规范的本质不是约束，而是帮助学生养成好习惯。我们的目标不是"管住"学生，而是"教会"学生自我管理。')

add_h2(doc, '（一）纪律与卫生：抓常规、重细节、讲方法')

add_h3(doc, '1. 课堂纪律怎么抓？')
add_bold_para(doc, '方法一：建立课堂信号')
doc.add_paragraph('很多老师上课喊"安静"，喊好几遍学生才静下来。分享一个简单有效的方法——"倒计时信号"：')
doc.add_paragraph('• 老师说："3——2——1——"（语速放慢，声音清晰）')
doc.add_paragraph('• 学生听到后，立刻停止说话，坐好看着老师')
doc.add_paragraph('• 开学第一周每天练习3-5次，形成习惯后，老师只要开口说"3"，学生就知道要安静了')

add_bold_para(doc, '方法二：正向激励优先')
doc.add_paragraph('原来的说法："张三，别说话了！" → 换成："我注意到王五一直在认真听讲，很好"')
doc.add_paragraph('原来的说法："李四，又走神！" → 换成："这一排同学坐得很端正，注意力很集中"')
doc.add_paragraph('为什么这样更有效？被表扬的学生会继续保持，没被表扬的学生会想"我也想被表扬"，那个走神的学生听到旁边同学被表扬，自然会回过神来。')

add_bold_para(doc, '方法三：座位安排有讲究')
doc.add_paragraph('把爱说话的两个学生分开，把注意力不集中的学生安排在靠前、靠中间的位置（老师目光容易扫到的地方），每个月调整一次座位。')

add_h3(doc, '2. 课间秩序怎么管？')
doc.add_paragraph('• 课间多走动：课间10分钟到走廊走一圈，你的存在本身就是管理。学生看到班主任在走廊，自然不会追逐打闹')
doc.add_paragraph('• 提前2分钟候课：上课铃响前站在教室门口，学生自然会收心。上课铃响时教室已经安静，可以直接开始上课')
doc.add_paragraph('• 发现矛盾苗头及时处理：看到两个学生吵架，立刻把他们分开（物理上分开），不要让他们继续对峙。分别单独谈话，问清原因')
doc.add_paragraph('话术示例："我刚才看到你和小明好像有点不愉快，能跟我说说发生什么了吗？""你现在可能很生气，这很正常。但你想想，如果动手打起来，会是什么后果？"')

add_h3(doc, '3. 考勤怎么抓才有效？')
doc.add_paragraph('• 设立"考勤员"：选一个负责的学生，每天早读前、下午第一节课前清点人数，发现有人没来立刻报告班主任')
doc.add_paragraph('• 缺勤必联系：第一时间打电话给家长。为什么第一时间？可能学生只是睡过头，一个电话就能解决；如果真的出事了，早一分钟知道就多一分安全')
doc.add_paragraph('• 经常迟到的学生要找原因：不要只批评，要了解原因——是起不来？路上堵车？家里有事？还是对学校有抵触？找到原因才能解决问题')
doc.add_paragraph('联系家长的话术："您好，我是XX的班主任。今天XX没来学校，我想确认一下是什么情况？是身体不舒服还是家里有事？"')

add_h3(doc, '4. 卫生方面，关键是习惯养成')
doc.add_paragraph('• 责任到人：把教室分成若干区域（黑板区、讲台区、各排地面），每个区域指定一个负责人。谁的区域不干净就找谁，比"大家一起打扫"更有效')
doc.add_paragraph('• 每天固定时间检查：早读前5分钟快速检查，不干净的立刻整改；放学前5分钟检查一天下来的卫生情况。固定时间形成习惯后，学生会自觉在这个时间前做好')
doc.add_paragraph('• 老师以身作则：讲台整洁、物品摆放有序，学生自然会跟着学')

add_h2(doc, '（二）网络暴力：预防为主、发现要早、处理要稳')

add_h3(doc, '1. 怎么预防？')
add_bold_para(doc, '开学第一周开主题班会，流程建议：')
doc.add_paragraph('1. 引入话题："你们有没有在网上看到过有人说别人的坏话？"')
doc.add_paragraph('2. 案例分析：播放一个网暴的真实案例，让学生看到受害者的伤害')
doc.add_paragraph('3. 换位思考："如果你是视频里那个被欺负的人，你会是什么感受？"')
doc.add_paragraph('4. 讨论规则：全班一起制定"班级网络行为公约"，全班签名')

add_bold_para(doc, '告诉学生：')
doc.add_paragraph('网络不是法外之地。传播他人隐私要赔偿，编造谣言可能构成诽谤罪，转发也可能承担连带责任。话术："你可能觉得只是转发了一下，但这条信息可能被几百人看到，对当事人造成的伤害是无法挽回的。法律上，转发者也可能要承担责任。"')

add_h3(doc, '2. 怎么发现？')
add_bold_para(doc, '需要警惕的信号：')
doc.add_paragraph('• 学生突然变得沉默寡言——可能在遭受网暴')
doc.add_paragraph('• 成绩突然下降——可能有心理压力')
doc.add_paragraph('• 不愿意来学校——可能在逃避什么')
doc.add_paragraph('• 经常独自一人——可能被孤立了')

add_bold_para(doc, '建立信任渠道：')
doc.add_paragraph('开学初就告诉学生："如果你被欺负了，可以来找我。我会帮你，不会到处说。"')

add_h3(doc, '3. 发现后怎么处理？')
doc.add_paragraph('1. 先安抚受害者："我知道你现在很难过，这确实不是你的错。我会帮你处理这件事。"让他先感受到支持和安全。')
doc.add_paragraph('2. 分别谈话：不要当众处理，分别找涉事学生了解情况')
doc.add_paragraph('3. 通知家长：让家长知道发生了什么，共同教育')
doc.add_paragraph('4. 保留证据：截图、保存聊天记录，必要时作为处理依据')
doc.add_paragraph('5. 跟进后续：处理完不是结束，接下来几天要关注双方状态')

add_h2(doc, '（三）手机管理：疏堵结合、家校协同')

add_h3(doc, '1. 开学第一周就明确规则')
doc.add_paragraph('规则示例：（1）学生原则上不带手机入校；（2）确需带手机，须家长书面申请；（3）入校后手机统一交班主任保管；（4）发现私藏手机，第一次警告，第二次通报家长，第三次纪律处分')

add_h3(doc, '2. 设置"手机保管箱"')
doc.add_paragraph('早读时学生把手机放入箱子，班主任锁好，放学时领取。')

add_h3(doc, '3. 学生偷偷玩手机怎么处理？')
doc.add_paragraph('不要当众处理，课后单独找学生谈话："我发现你上课玩手机了。能告诉我为什么吗？我们来定个计划，你把手机先交给我保管，坚持一周，你觉得怎么样？"')

add_h2(doc, '（四）发挥学生力量：培养"小助手"')
doc.add_paragraph('一个人管几十个学生很累，但如果我们培养好学生骨干，就多了几十双眼睛、几十个帮手。')

add_bold_para(doc, '校园领航员怎么培养？')
doc.add_paragraph('• 选人看三点：责任心（说到做到吗？）、威信（其他学生听他的吗？）、公正（会不会偏袒朋友？）')
doc.add_paragraph('• 培训内容：职责是什么（维护秩序、劝阻违纪、报告情况）、可以做什么（口头劝阻、提醒同学）、不能做什么（不能动手、不能骂人、不能私自处罚）、处理不了怎么办（报告老师）')
doc.add_paragraph('• 定期交流：每周开一次短会（10-15分钟），了解情况、解决问题、给予指导')
doc.add_paragraph('• 适当激励：优秀领航员在班会上表彰、综合素质评价加分，让他们感受到被认可')

# 第二部分
add_h1(doc, '二、校园安全：重在预防、贵在细节')

add_h2(doc, '（一）班主任怎么做')

add_bold_para(doc, '开学第一周的安全工作清单：')
doc.add_paragraph('• 第一天上午：核对到校情况，未到学生立即联系家长')
doc.add_paragraph('• 第一天下午：安全第一课（交通、消防、防欺凌、防溺水、用电、食品）')
doc.add_paragraph('• 前三天：教室安全检查（门窗、插座、桌椅、消防器材）')
doc.add_paragraph('• 前三天：违禁物品清查（先自查上交，再抽查）')
doc.add_paragraph('• 第一周：排查矛盾纠纷（问信得过的学生）')

add_bold_para(doc, '日常安全工作：')
doc.add_paragraph('• 每天：晨午检、放学检查')
doc.add_paragraph('• 每周：周五放学前提醒周末安全事项')
doc.add_paragraph('• 发现问题即时上报：设施隐患→后勤处，学生矛盾→德育处')

add_h2(doc, '（二）任课老师怎么做')
doc.add_paragraph('• 上课前：清点人数，学生没来马上问班主任')
doc.add_paragraph('• 课堂上：关注学生状态，身体不适、情绪异常及时处理')
doc.add_paragraph('• 实验课、体育课：操作规范讲清楚，危险动作立即制止')
add_bold_para(doc, '处理流程：')
doc.add_paragraph('发现异常 → 先确保安全 → 了解情况 → 能处理的处理 → 处理不了的上报')

# 第三部分
add_h1(doc, '三、教育惩戒：用好尺子、守住底线')

add_h2(doc, '（一）什么情况可以用惩戒')
doc.add_paragraph('• 不服从教育管理、扰乱课堂秩序')
doc.add_paragraph('• 欺负同学、打架斗殴')
doc.add_paragraph('• 损坏公物、违反校规')
doc.add_paragraph('• 携带违禁物品、考试作弊')
doc.add_paragraph('• 旷课逃学、多次违纪不改')

add_h2(doc, '（二）惩戒怎么选')
add_bold_para(doc, '轻微违纪，当场处理：')
doc.add_paragraph('• 扰乱课堂 → 点名批评（点到为止）')
doc.add_paragraph('• 上课说话 → 罚站反省（不超过一节课）')
doc.add_paragraph('• 轻微违纪 → 口头/书面检讨（让学生说出错在哪）')
doc.add_paragraph('• 不完成作业 → 适当增加作业（适度，不要罚抄几十遍）')
doc.add_paragraph('• 需要谈话 → 课后留校（不超过一课时，告知家长）')

add_bold_para(doc, '情节较重，学校处理：')
doc.add_paragraph('德育处训导、通报批评、纪律处分、心理辅导')

add_h2(doc, '（三）惩戒时要注意什么')

add_bold_para(doc, '四个"要"：')
doc.add_paragraph('• 要说明原因："你刚才在课堂上大声说话，影响了其他同学学习，所以我要让你站起来反省。"')
doc.add_paragraph('• 要听取申辩："你有什么想说的吗？"')
doc.add_paragraph('• 要关注效果：惩戒后观察学生有没有认识错误')
doc.add_paragraph('• 要及时记录：填写《教育惩戒记录表》')

add_bold_para(doc, '四个"不要"：')
doc.add_paragraph('• 不要体罚（打、踢、罚跪、罚站超时）')
doc.add_paragraph('• 不要侮辱（骂人、起外号、当众羞辱）')
doc.add_paragraph('• 不要连坐（一个人犯错惩罚全班）')
doc.add_paragraph('• 不要因成绩惩戒（成绩差不是违纪）')

add_h2(doc, '（四）遇到棘手情况怎么办')

add_bold_para(doc, '学生不服管：')
doc.add_paragraph('• 冷处理：先让双方冷静')
doc.add_paragraph('• 换人谈：换个老师可能效果更好')
doc.add_paragraph('• 请家长：让家长参与教育')
doc.add_paragraph('• 记录在案：保留处理过程记录')

add_bold_para(doc, '家长不理解：')
doc.add_paragraph('• 耐心解释：说清学生违纪事实')
doc.add_paragraph('• 展示证据：有记录、有证人')
doc.add_paragraph('• 换位思考："我理解您心疼孩子，但如果不处理，对他是不负责任的"')
doc.add_paragraph('• 寻求支持：请德育处介入协调')

# 结语
add_h1(doc, '四、结语')
doc.add_paragraph('各位老师，今天分享的这些方法，都是一线实践中总结出来的经验。')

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

doc.add_paragraph('新学期，新开始。希望这些方法能帮助大家把工作做得更轻松、更有效。如果在实践中遇到问题，随时可以交流，我们一起想办法。')

doc.add_paragraph('教育工作是良心活，也是技术活。我们面对的是一个个鲜活的生命，每一个学生都值得我们用心对待。有时候我们的一句话、一个举动，可能就会影响一个学生的一生。让我们一起努力，用专业的方法、用心的态度，把每一项工作都做实、做细、做好。')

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
