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

add_bold_para(doc, '纪律方面，分享几个实用方法：')

add_h3(doc, '课堂纪律怎么抓？')
doc.add_paragraph('• 建立课堂信号：比如"3-2-1"倒计时，学生听到后安静坐好，比大声喊"安静"更有效')
doc.add_paragraph('• 正向激励优先：先表扬认真听讲的学生，比批评走神的学生效果更好')
doc.add_paragraph('• 课堂节奏要变化：每15分钟换一种活动方式，学生注意力有限，长时间同一节奏容易走神')
doc.add_paragraph('• 座位安排有讲究：把容易走神、爱说话的学生分散安排，不要集中在某个区域')

add_h3(doc, '课间秩序怎么管？')
doc.add_paragraph('• 课间多走动：班主任课间到走廊转一转，"在场"本身就是最好的管理')
doc.add_paragraph('• 提前2分钟候课：上课前到教室门口站一站，学生自然会收心')
doc.add_paragraph('• 发现苗头及时处理：两个学生有矛盾苗头，及时分开、分别谈话，比事后处理容易得多')

add_h3(doc, '考勤怎么抓才有效？')
doc.add_paragraph('• 建立缺勤追踪机制：设一个"考勤员"，每天第一节课前报告到校情况')
doc.add_paragraph('• 缺勤必联系：不管什么原因，没到校的学生第一时间联系家长，既是安全需要，也是让家长感受到学校的负责')
doc.add_paragraph('• 经常迟到的学生：不要只批评，要了解原因——是起不来？路上堵车？家里有事？找到原因才能解决问题')

add_h3(doc, '集会纪律怎么维持？')
doc.add_paragraph('• 固定座位：每个班级固定区域，每个学生固定位置，一目了然')
doc.add_paragraph('• 提前约定信号：比如"举手"表示安静、"鼓掌"表示结束，减少大声喊叫')
doc.add_paragraph('• 班主任全程在场：站在班级侧面，既能看到全班，又不妨碍学生')

add_bold_para(doc, '卫生方面，关键是习惯养成：')
doc.add_paragraph('• 每人有责任区：自己的桌椅、地面一小块区域，责任到人比"大家一起打扫"更有效')
doc.add_paragraph('• 每天固定时间检查：比如早读前5分钟、放学前5分钟，形成习惯')
doc.add_paragraph('• 榜样示范：每周评选"整洁之星"，正向激励比批评更有用')
doc.add_paragraph('• 老师也要以身作则：讲台整洁、物品摆放有序，学生自然会跟着学')

add_h2(doc, '（二）网络暴力：预防为主、发现要早、处理要稳')
doc.add_paragraph('网络暴力是新时代的新问题，很多老师觉得"看不见、管不了"。其实我们有很多可以做的地方。')

add_bold_para(doc, '怎么预防？')
doc.add_paragraph('• 开学第一周开主题班会：让学生讨论"如果你被网暴了，你是什么感受？"换位思考比说教更有用')
doc.add_paragraph('• 分享真实案例：不用太远，网上的案例很多，让学生看到网暴的真实伤害')
doc.add_paragraph('• 建立"网络行为公约"：全班一起讨论制定，学生参与制定的规则，执行起来更自觉')
doc.add_paragraph('• 告诉学生：网络不是法外之地：转发谣言、传播他人隐私，都是要负责任的')

add_bold_para(doc, '怎么发现？')
doc.add_paragraph('• 关注情绪变化：突然沉默、不愿来校、成绩下滑的学生，可能正在遭受网暴')
doc.add_paragraph('• 建立信任渠道：告诉学生"如果你被欺负了，可以告诉我"，让学生知道可以求助')
doc.add_paragraph('• 留意小道消息：学生之间的"瓜"，往往藏着问题的线索')
doc.add_paragraph('• 家长反馈：有些家长会发现孩子在家情绪异常，保持沟通渠道畅通')

add_bold_para(doc, '发现后怎么处理？')
doc.add_paragraph('• 先安抚受害者：告诉他"这不是你的错"，让他感受到支持')
doc.add_paragraph('• 分别谈话：不要当众处理，分别找涉事学生了解情况')
doc.add_paragraph('• 通知家长：让家长知道发生了什么，共同教育')
doc.add_paragraph('• 保留证据：截图、保存聊天记录，必要时作为处理依据')
doc.add_paragraph('• 跟进后续：处理完不是结束，要持续关注双方的状态')

add_h2(doc, '（三）手机管理：疏堵结合、家校协同')
doc.add_paragraph('手机问题是很多老师头疼的问题。完全禁止不现实，关键是引导学生合理使用。')

add_bold_para(doc, '几个实用的方法：')
doc.add_paragraph('• 开学第一周就明确规则：手机怎么管、违反了怎么处理，说清楚、写在班规里')
doc.add_paragraph('• 设置"手机保管箱"：早读时收上来，放学发下去，养成习惯就不觉得麻烦')
doc.add_paragraph('• 和家长达成共识：通过家长会、班级群，告诉家长学校的手机管理要求，请家长配合')
doc.add_paragraph('• 引导学生自我管理：让学生自己记录每天手机使用时间，培养自我觉察')
doc.add_paragraph('• 提供替代方案：想玩手机的时候可以做什么？看书、运动、聊天——给出具体的选择')

add_bold_para(doc, '遇到学生偷偷玩手机怎么办？')
doc.add_paragraph('• 私下处理：不要当众没收、当众批评，保护学生自尊')
doc.add_paragraph('• 了解原因：为什么玩？无聊？逃避？上瘾？找到原因才能对症下药')
doc.add_paragraph('• 约定改进计划：和学生一起制定计划，比单方面惩罚更有效')
doc.add_paragraph('• 通知家长配合：家庭和学校一起努力，效果才好')

add_h2(doc, '（四）发挥学生力量：培养"小助手"')
doc.add_paragraph('一个人管几十个学生很累，但如果我们培养好学生骨干，就多了几十双眼睛、几十个帮手。')

add_bold_para(doc, '校园领航员怎么培养？')
doc.add_paragraph('• 选人要慎重：选择有责任心、有威信的学生，不是成绩好的就行')
doc.add_paragraph('• 培训要跟上：告诉他们具体要做什么、怎么做，不能只给任务不给方法')
doc.add_paragraph('• 权力要明确：他们可以做什么、不能做什么，边界要清楚')
doc.add_paragraph('• 定期交流：每周碰一次头，了解情况、解决问题、给予指导')
doc.add_paragraph('• 适当激励：优秀领航员表彰、加分等，让他们感受到被认可')

# 第二部分
add_h1(doc, '二、校园安全：重在预防、贵在细节')
doc.add_paragraph('安全工作不是等出了问题再处理，而是把工作做在前面。我想和大家分享一些具体怎么做的方法。')

add_h2(doc, '（一）班主任怎么做')

add_bold_para(doc, '开学第一周的安全工作清单：')
doc.add_paragraph('第一天：核对到校情况——逐一点名，未到学生立即联系家长')
doc.add_paragraph('第一天：安全第一课——用30分钟讲安全，用案例、讨论的方式')
doc.add_paragraph('前三天：教室安全检查——带着学生一起查：门窗、插座、桌椅、消防器材')
doc.add_paragraph('前三天：违禁物品清查——让学生自己先检查上交，再抽查')
doc.add_paragraph('第一周：排查矛盾纠纷——问、看、听，了解假期有没有发生什么')

add_bold_para(doc, '日常安全工作怎么常态化？')
doc.add_paragraph('• 晨午检不走过场：看看学生脸色、问问身体状况、注意情绪变化')
doc.add_paragraph('• 课间多转转：走廊、楼梯、操场，出现的地方多，事故就少')
doc.add_paragraph('• 放学看一看：学生离校时在门口站一站，既是目送，也是检查')
doc.add_paragraph('• 每周一次安全提醒：周五放学前，提醒周末安全事项')
doc.add_paragraph('• 发现问题即时上报：不拖、不等，小问题及时报，大问题不会来')

add_bold_para(doc, '怎么发现安全隐患？')
doc.add_paragraph('• 眼睛多看：走路时看看地面、看看墙角、看看天花板')
doc.add_paragraph('• 耳朵多听：学生聊天时听一听，往往能发现问题')
doc.add_paragraph('• 嘴巴多问：问学生"最近有什么事吗？"，有些事学生会主动说')
doc.add_paragraph('• 心里多想：这个角落会不会有人躲着？这个时间段会不会出事？')

add_h2(doc, '（二）任课老师怎么做')
doc.add_paragraph('安全不只是班主任的事，每一位老师都是安全员。')

add_bold_para(doc, '课堂上的安全：')
doc.add_paragraph('• 课前清点人数：学生没来，马上问班主任')
doc.add_paragraph('• 课堂上关注状态：学生身体不适、情绪异常，及时发现')
doc.add_paragraph('• 实验课、体育课：操作规范要讲清楚，危险动作要制止')
doc.add_paragraph('• 不空堂、不脱岗：你在，学生就安全')

add_bold_para(doc, '发现问题的处理流程：')
doc.add_paragraph('发现异常 → 先确保安全 → 再了解情况 → 能处理的处理 → 处理不了的上报')

add_h2(doc, '（三）各部门怎么配合')
doc.add_paragraph('安全是一个体系，需要各部门协同。')
doc.add_paragraph('• 教导处：把安全教育纳入教学计划，定期检查落实')
doc.add_paragraph('• 德育处：建立学生心理档案，关注重点学生，畅通举报渠道')
doc.add_paragraph('• 后勤处：定期巡查设施设备，发现问题及时维修')
doc.add_paragraph('• 门卫：把好校门关，陌生人不随便进，学生不随便出')

# 第三部分
add_h1(doc, '三、教育惩戒：用好尺子、守住底线')
doc.add_paragraph('教育惩戒是老师的权利，也是责任。怎么用好用对，我想和大家分享几点。')

add_h2(doc, '（一）先明确：什么情况可以用惩戒')
doc.add_paragraph('学生有这些行为，可以考虑惩戒：')
doc.add_paragraph('• 不服从教育管理、扰乱课堂秩序')
doc.add_paragraph('• 欺负同学、打架斗殴')
doc.add_paragraph('• 损坏公物、违反校规')
doc.add_paragraph('• 携带违禁物品、考试作弊')
doc.add_paragraph('• 旷课逃学、多次违纪不改')

add_h2(doc, '（二）惩戒怎么选：看情节、看态度、看效果')

add_bold_para(doc, '轻微违纪，当场处理：')
doc.add_paragraph('• 点名批评——扰乱课堂、不交作业，点到为止，不过度')
doc.add_paragraph('• 罚站反省——上课说话、不专心，不超过一节课')
doc.add_paragraph('• 口头检讨——轻微违纪，让学生说出错在哪')
doc.add_paragraph('• 增加作业——不完成学习任务，适度，不变成体罚')
doc.add_paragraph('• 课后留校——需要单独谈话，不超过一课时，告知家长')

add_bold_para(doc, '情节较重，学校处理：')
doc.add_paragraph('• 德育处训导')
doc.add_paragraph('• 通报批评')
doc.add_paragraph('• 纪律处分（警告、记过等）')
doc.add_paragraph('• 心理辅导干预')

add_h2(doc, '（三）惩戒时要注意什么')

add_bold_para(doc, '四个"要"：')
doc.add_paragraph('• 要说明原因：让学生知道为什么被惩戒')
doc.add_paragraph('• 要听取申辩：给学生说话的机会')
doc.add_paragraph('• 要关注效果：惩戒后观察学生反应，有没有认识错误')
doc.add_paragraph('• 要及时记录：填写记录表，既是保护学生，也是保护自己')

add_bold_para(doc, '四个"不要"：')
doc.add_paragraph('• 不要体罚：打、踢、推、罚跪，绝对不行')
doc.add_paragraph('• 不要侮辱：骂人、起外号、当众羞辱，会伤害学生自尊')
doc.add_paragraph('• 不要连坐：一个人犯错惩罚全班，不公平')
doc.add_paragraph('• 不要因成绩惩戒：成绩差不是违纪，不能用惩戒方式')

add_h2(doc, '（四）遇到棘手情况怎么办')

add_bold_para(doc, '学生不服管怎么办？')
doc.add_paragraph('• 冷处理：先让双方冷静下来')
doc.add_paragraph('• 换人谈：换一个老师、换一种方式')
doc.add_paragraph('• 请家长：让家长参与教育')
doc.add_paragraph('• 记录在案：保留处理过程的记录')

add_bold_para(doc, '家长不理解怎么办？')
doc.add_paragraph('• 耐心解释：说明学生的问题、学校的处理依据')
doc.add_paragraph('• 展示证据：有记录、有依据，家长更容易接受')
doc.add_paragraph('• 换位思考：理解家长的担心，也请家长理解学校的难处')
doc.add_paragraph('• 寻求支持：处理不了的，及时上报德育处')

# 结语
add_h1(doc, '四、结语')
doc.add_paragraph('各位老师，今天和大家分享的这些方法，不是什么高深的理论，都是一线实践中总结出来的经验。')

add_bold_para(doc, '行为规范的落地，关键是：')
doc.add_paragraph('• 把"管"变成"导"——教学生自我管理')
doc.add_paragraph('• 把"要求"变成"方法"——告诉学生具体怎么做')
doc.add_paragraph('• 把"一个人"变成"一群人"——发挥学生骨干的作用')
doc.add_paragraph('• 把"一阵风"变成"常态化"——每天坚持比突击检查有效')

add_bold_para(doc, '安全工作的关键，是：')
doc.add_paragraph('• 把工作做在前面——预防比处理重要')
doc.add_paragraph('• 把细节做到位——事故往往出在细节')
doc.add_paragraph('• 把责任落到人——人人有事做、事事有人管')
doc.add_paragraph('• 把习惯养起来——安全意识要变成日常习惯')

add_bold_para(doc, '教育惩戒的关键，是：')
doc.add_paragraph('• 用在当用处——该管的时候要管')
doc.add_paragraph('• 用在适度处——过犹不及')
doc.add_paragraph('• 用在爱护处——惩戒是为了教育，不是为了惩罚')
doc.add_paragraph('• 用在规范处——程序要对、记录要全')

doc.add_paragraph('新学期，新开始。希望这些方法能帮助大家把工作做得更轻松、更有效。如果在实践中遇到问题，随时可以交流，我们一起想办法。')
doc.add_paragraph('最后，我想说的是，教育工作是良心活，也是技术活。我们面对的是一个个鲜活的生命，每一个学生都值得我们用心对待。有时候我们的一句话、一个举动，可能就会影响一个学生的一生。所以，让我们一起努力，用专业的方法、用心的态度，把每一项工作都做实、做细、做好。')

doc.add_paragraph()
p = doc.add_paragraph('最后，祝愿各位老师在新学期工作顺利、身体健康、万事如意！')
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
