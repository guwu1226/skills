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
doc.add_paragraph('我们学校是一所初级中学，面对的是12到15岁的青少年。这个年龄段的学生正处于青春期，身心都在发生巨大的变化。他们渴望独立却又依赖成人，追求同伴认同却又容易冲动，自尊心强却又情绪敏感。这些特点决定了我们的教育方式必须与之相适应——既要有原则和底线，又要有温度和耐心。')
doc.add_paragraph('今天的会议，我想和大家分享三个方面的内容：学生行为规范怎么抓、校园安全怎么做、教育惩戒怎么用。重点不是讲"要求"，而是和大家一起探讨"方法"——如何根据初中生的特点，把这些工作落到实处。')

# 第一部分
add_h1(doc, '一、学生行为规范：从"管"到"导"')
doc.add_paragraph('行为规范的本质不是约束，而是帮助学生养成好习惯。对于初中生来说，这个阶段正是习惯养成的关键期，也是叛逆心理的高发期。如果我们只是一味地"管"，往往会适得其反。我们需要的是"导"——引导他们认识规则的意义，引导他们学会自我管理。')
doc.add_paragraph('根据学校制定的学生行为规范，结合初中生的年龄特点，学生应当遵守以下基本要求：尊敬师长、团结同学、礼貌待人；按时到校，不迟到、不早退、不旷课；上课专心听讲，认真完成作业；遵守课堂纪律，不扰乱教学秩序；爱护公物，保护校园环境；诚实守信，不作弊、不撒谎；不打架斗殴，不欺凌同学；不携带手机进入教学区域；不携带管制刀具、易燃易爆等危险物品进入校园；仪表端庄，穿着校服，不留怪异发型。')
doc.add_paragraph('这些是基本要求，但怎么让初中生真正做到？我分享一些具体的方法。')

add_h2(doc, '（一）纪律与卫生：抓常规、重细节、讲方法')

add_h3(doc, '1. 课堂纪律怎么抓？')
add_bold_para(doc, '了解初中生的注意力特点：')
doc.add_paragraph('初中生的注意力持续时间大约15-20分钟，比小学生长，但比高中生短。如果一节课45分钟都是老师讲，后半节课很多学生会走神、犯困、做小动作。这不是他们"不听话"，而是生理发育阶段的正常现象。')

add_bold_para(doc, '方法一：建立课堂信号——"倒计时"')
doc.add_paragraph('很多老师上课喊"安静"，喊好几遍学生才静下来。初中生特别不喜欢被"命令"，你越喊他越不想听。试试这个方法：老师说"3——2——1——"（语速放慢，声音不大但清晰），学生听到后立刻停止说话，坐好看着老师。开学第一周每天练习3-5次，形成习惯。为什么有效？倒计时给学生一个明确的"收尾时间"，比突然喊"安静"更容易接受。这不是"命令"，而是一个"信号"。')

add_bold_para(doc, '方法二：正向激励优先')
doc.add_paragraph('初中生的自尊心特别强，特别在意"面子"。当众批评往往会激起他们的逆反心理——你越批评，他越要跟你对着干。换一种方式：')
doc.add_paragraph('原来的说法"张三，别说话了！"换成"我注意到王五一直在认真听讲，很好"——不伤张三的面子，但他知道老师注意到了。')
doc.add_paragraph('原来的说法"李四，又走神！"换成"这一排同学坐得很端正，注意力很集中"——李四听到后会觉得"我也要被表扬"。')

add_bold_para(doc, '方法三：课堂节奏要变化')
doc.add_paragraph('考虑到初中生注意力持续时间，建议：讲课15分钟后安排互动环节（提问、小组讨论、做一道题），一节课安排2-3个活动转换点。')

add_bold_para(doc, '方法四：座位安排有讲究')
doc.add_paragraph('初中生特别在意同伴关系，"跟谁坐在一起"对他们来说是很重要的事。建议：把爱说话的两个学生分开；把注意力不集中的学生安排在靠前、靠中间的位置；关注"小圈子"——几个学生经常凑在一起违纪要适当打散；每个月调整一次座位。')

add_h3(doc, '2. 课间秩序怎么管？')
doc.add_paragraph('初中生活泼好动，课间追逐打闹是常见现象。但也要注意安全，避免意外伤害。')
doc.add_paragraph('• 课间多走动：课间10分钟到走廊走一圈，你的存在本身就是管理')
doc.add_paragraph('• 提前2分钟候课：上课铃响前站在教室门口，学生自然会收心')
doc.add_paragraph('• 关注"小团体"活动：初中生喜欢"抱团"，几个学生聚在一起容易出事')
add_bold_para(doc, '发现矛盾苗头怎么处理？')
doc.add_paragraph('初中生情绪波动大，容易冲动。两个学生吵架，可能几分钟前还是"好朋友"，现在就"翻脸"了。处理流程：看到吵架立刻分开（物理上分开）；不要当场问"怎么回事"，先让双方冷静；分别单独谈话（初中生特别在意"面子"，不要当众处理）；问清楚原因，帮助他们分析后果。')
doc.add_paragraph('话术："我刚才看到你和小明好像有点不愉快，能跟我说说发生什么了吗？""我知道你现在可能很生气，这很正常。但你想想，如果动手打起来，会是什么后果？"')

add_h3(doc, '3. 考勤怎么抓才有效？')
doc.add_paragraph('初中生开始有"自主意识"，有时候不想来学校可能不是因为"懒"，而是遇到了问题。')
doc.add_paragraph('• 设立"考勤员"：每天早读前、下午第一节课前清点人数，发现有人没来立刻报告班主任')
doc.add_paragraph('• 缺勤必联系：第一时间打电话给家长。可能学生只是睡过头；也可能是在学校遇到了问题不想来；也可能是被同学欺负了不敢来')
doc.add_paragraph('• 经常迟到的学生要找原因：初中生迟到不一定是"懒"，可能是晚上玩手机睡太晚、对某门课有抵触、在学校被欺负、和同学有矛盾、早恋影响作息等。')
doc.add_paragraph('联系家长的话术："您好，我是XX的班主任。今天XX没来学校，我想确认一下是什么情况？孩子最近在家有没有什么异常表现？"')

add_h3(doc, '4. 卫生方面，关键是习惯养成')
doc.add_paragraph('• 责任到人：把教室分成若干区域，每个区域指定一个负责人')
doc.add_paragraph('• 每天固定时间检查：早读前5分钟、放学前5分钟')
doc.add_paragraph('• 老师以身作则：讲台整洁、物品摆放有序')
doc.add_paragraph('• 关注"角落"：初中生喜欢躲在角落里，教室后面的角落、卫生间的角落，容易成为"脏乱差"的地方')

add_h2(doc, '（二）网络暴力：初中生的高发问题')
doc.add_paragraph('网络暴力在初中阶段尤其突出。为什么？因为初中生特别在意同伴评价，又缺乏成熟的判断力，很容易跟风、起哄。')

add_h3(doc, '1. 怎么预防？')
add_bold_para(doc, '开学第一周开主题班会：')
doc.add_paragraph('1. 引入话题："你们有没有在网上看到过有人说别人的坏话？或者转发过嘲笑别人的视频？"')
doc.add_paragraph('2. 案例分析：播放一个网暴的真实案例，让学生看到受害者受到的伤害')
doc.add_paragraph('3. 换位思考："如果你是被欺负的人，你会是什么感受？你敢来学校吗？"')
doc.add_paragraph('4. 讨论规则：全班一起制定"班级网络行为公约"，全班签名')
add_bold_para(doc, '特别提醒初中生：')
doc.add_paragraph('网络不是法外之地；传播他人隐私照片要赔偿；编造谣言可能构成诽谤罪；14岁以上就要承担刑事责任了。')

add_h3(doc, '2. 怎么发现？')
add_bold_para(doc, '需要警惕的信号：')
doc.add_paragraph('• 学生突然变得沉默寡言——可能在遭受网暴')
doc.add_paragraph('• 成绩突然下降——可能有心理压力')
doc.add_paragraph('• 不愿意来学校——可能在逃避什么')
doc.add_paragraph('• 情绪波动特别大——青春期叠加心理压力')
doc.add_paragraph('• 在社交媒体上发布消极言论——可能有心理危机')
add_bold_para(doc, '建立信任渠道：')
doc.add_paragraph('初中生遇到问题往往不愿意告诉老师和家长，觉得"说了也没用"或者"说了更丢人"。我们需要让他们知道可以信任我们。"如果你被欺负了，或者在网上看到了什么让你不舒服的东西，可以来找我。我会帮你，不会到处说。"')

add_h3(doc, '3. 发现后怎么处理？')
doc.add_paragraph('1. 先安抚受害者：初中生的情绪容易崩溃，要让他感受到支持')
doc.add_paragraph('2. 分别谈话：不要当众处理，初中生特别在意"面子"')
doc.add_paragraph('3. 通知家长：让家长知道发生了什么，但要注意方式')
doc.add_paragraph('4. 保留证据：截图、保存聊天记录')
doc.add_paragraph('5. 跟进后续：初中生的情绪恢复需要时间，要持续关注')

add_h2(doc, '（三）手机管理：初中生的"头号难题"')
doc.add_paragraph('手机问题是初中阶段最棘手的问题之一。初中生对手机的依赖程度很高，很多学生"手机不离手"。')

add_h3(doc, '1. 了解初中生为什么沉迷手机')
doc.add_paragraph('• 社交需求：和同学聊天、刷朋友圈')
doc.add_paragraph('• 娱乐需求：打游戏、刷短视频')
doc.add_paragraph('• 逃避需求：逃避学习压力、家庭矛盾')
doc.add_paragraph('• 从众心理：别人都在玩，我也要玩')

add_h3(doc, '2. 开学第一周就明确规则')
doc.add_paragraph('规则示例：（1）学生原则上不带手机入校；（2）确需带手机须家长书面申请；（3）入校后手机统一交班主任保管；（4）发现私藏手机第一次警告，第二次通报家长，第三次纪律处分。')

add_h3(doc, '3. 学生偷偷玩手机怎么处理？')
doc.add_paragraph('不要当众处理！当众没收、当众批评会严重伤害初中生的自尊心，可能引起激烈的反弹。私下处理：课后单独谈话；了解原因；和学生约定改进计划；通知家长配合。')
doc.add_paragraph('话术："我发现你上课玩手机了。能告诉我为什么吗？是不是遇到了什么事？""我理解你可能控制不住自己，手机确实很有吸引力。我们来定个计划，你把手机先交给我保管，坚持一周，看看能不能做到？"')

add_h2(doc, '（四）关注初中生的心理健康')
doc.add_paragraph('初中阶段是心理问题的高发期。学业压力、同伴关系、家庭矛盾、青春期的生理变化，都可能引发心理问题。')
add_bold_para(doc, '需要关注的信号：')
doc.add_paragraph('• 情绪波动特别大，时而亢奋时而低落')
doc.add_paragraph('• 经常说"没意思""活着没意思"')
doc.add_paragraph('• 睡眠出现严重问题（失眠或嗜睡）')
doc.add_paragraph('• 食欲明显变化')
doc.add_paragraph('• 对以前喜欢的事情失去兴趣')
doc.add_paragraph('• 有自伤行为（割手腕等）')
add_bold_para(doc, '发现这些信号怎么办？')
doc.add_paragraph('及时与家长沟通；报告学校心理健康教师；必要时建议家长带孩子看专业医生。')

add_h2(doc, '（五）发挥学生力量：培养"小助手"')
doc.add_paragraph('初中生特别在意同伴的看法，同伴的影响力有时候比老师还大。我们可以利用这个特点，培养好学生骨干。校园领航员怎么培养？选人看三点：责任心、威信、公正。培训内容：职责是什么、可以做什么、不能做什么。定期交流：每周开一次短会。适当激励：优秀领航员表彰。')

# 第二部分
add_h1(doc, '二、校园安全：重在预防、贵在细节')

add_h2(doc, '（一）班主任怎么做')
add_bold_para(doc, '开学第一周的安全工作清单：')
doc.add_paragraph('• 第一天上午：核对到校情况，未到学生立即联系家长')
doc.add_paragraph('• 第一天下午：安全第一课（交通、消防、防欺凌、防溺水、用电、食品、心理健康）')
doc.add_paragraph('• 前三天：教室安全检查（门窗、插座、桌椅、消防器材）')
doc.add_paragraph('• 前三天：违禁物品清查（刀具、打火机、尖锐器物、易燃易爆品、电子烟）')
doc.add_paragraph('• 第一周：排查矛盾纠纷')

add_bold_para(doc, '初中校园安全的特点：')
doc.add_paragraph('初中生活泼好动，喜欢"冒险"，安全意识薄弱。常见的安全问题包括：课间追逐打闹导致摔伤碰撞；上下楼梯拥挤踩踏；体育课实验课操作不当；校园欺凌；交通安全（骑电动车不戴头盔）；溺水（夏季高发）。')

add_h2(doc, '（二）任课老师怎么做')
doc.add_paragraph('"一岗双责"：上课前清点人数；课堂上关注学生状态；实验课体育课特别注意安全；不脱岗不空堂。')
doc.add_paragraph('处理流程：发现异常 → 先确保安全 → 了解情况 → 能处理的处理 → 处理不了的上报')

add_h2(doc, '（三）各部门怎么配合')
doc.add_paragraph('• 教导处：统筹落实安全教育，将安全教育纳入学期计划')
doc.add_paragraph('• 德育处：牵头校园欺凌专项治理，关注学生心理健康')
doc.add_paragraph('• 后勤处：校舍全域排查，消除安全隐患')
doc.add_paragraph('• 门卫：严格入校管理，校园24小时巡逻')

# 第三部分
add_h1(doc, '三、教育惩戒：用好尺子、守住底线')
doc.add_paragraph('初中生正处于青春期，心理敏感，叛逆心理强。教育惩戒在这个阶段尤其需要讲究方法和尺度。')

add_h2(doc, '（一）什么是教育惩戒')
doc.add_paragraph('教育惩戒是指学校、教师基于教育目的，对违规违纪学生进行管理、训导或矫治，促使学生认识错误、改正错误的教育行为。')

add_h2(doc, '（二）什么情况可以用惩戒')
doc.add_paragraph('故意不完成教学任务或不服从管理；扰乱课堂秩序；打架斗殴欺凌同学；言行失范；损坏公物；携带手机不听劝阻；考试作弊旷课逃学；其他违反校规校纪的行为。')

add_h2(doc, '（三）惩戒怎么选')
add_bold_para(doc, '一般惩戒（教师当场实施）：')
doc.add_paragraph('点名批评（点到为止，不要当众羞辱——初中生特别在意面子）；责令赔礼道歉做检讨；适当增加运动要求；适当增加学习要求；承担校内服务；站立面壁思过（不超过一节课）；课后教导（不超过一课时）；暂停参加外出活动。')

add_bold_para(doc, '较重惩戒（学校实施）：')
doc.add_paragraph('学校负责人予以训导；承担校内服务；暂停参加外出活动；隔离反省（不超过半天）；心理健康教师辅导干预。')

add_bold_para(doc, '严重惩戒（纪律处分）：')
doc.add_paragraph('警告、严重警告、记过、留校察看；校内公益服务；专门心理辅导；改变教育环境（不超过一周）。')

add_h2(doc, '（四）惩戒时要注意什么——初中生的特殊考量')

add_bold_para(doc, '四个"要"：')
doc.add_paragraph('1. 要说明原因：初中生需要知道"为什么"，不能只是"因为我说了算"。"你刚才在课堂上大声说话，影响了其他同学学习，这是违反课堂纪律的，所以我要让你站起来反省。你觉得这样公平吗？"')
doc.add_paragraph('2. 要听取申辩：给初中生说话的机会，让他们感受到被尊重。"你有什么想说的吗？"——不得因学生申辩而加重惩戒。')
doc.add_paragraph('3. 要关注效果：惩戒后观察学生有没有认识错误的态度？情绪是否稳定？（初中生情绪波动大，要特别注意）后续有没有改进？')
doc.add_paragraph('4. 要及时记录：填写《教育惩戒记录表》，保存不少于三年。')

add_bold_para(doc, '四个"不要"——绝对禁止：')
doc.add_paragraph('1. 不要体罚：击打、刺扎、推搡；罚跪、罚跑圈；罚站超过一节课；烈日下或严寒中罚站。')
doc.add_paragraph('2. 不要侮辱：初中生的自尊心特别脆弱，以下行为会造成严重心理伤害——骂人、起侮辱性外号；当众羞辱；讽刺挖苦（"你脑子进水了吧""你怎么这么笨"）。')
doc.add_paragraph('3. 不要连坐：一个人犯错惩罚全班，是不公平的。')
doc.add_paragraph('4. 不要因成绩惩戒：成绩差不是违纪，不能用惩戒方式对待学习困难的学生。')

add_h2(doc, '（五）遇到棘手情况怎么办')
add_bold_para(doc, '学生不服管：')
doc.add_paragraph('初中生叛逆心理强，"不服管"是常见现象。冷处理：先让双方冷静；换人谈：换个老师可能效果更好；找原因：是不是有什么原因导致学生有抵触情绪？请家长：让家长参与教育；记录在案：保留处理过程记录。')
doc.add_paragraph('紧急情况：学生情绪失控、有自伤或伤人倾向时，立即报告学校，必要时拨打110。')

add_bold_para(doc, '家长不理解：')
doc.add_paragraph('耐心解释：说清学生违纪事实；展示证据：有记录有证人；换位思考："我理解您心疼孩子，但如果不处理，对他是不负责任的"；寻求支持：请德育处介入协调。')
doc.add_paragraph('学校保障：教师正当实施教育惩戒，因意外因素导致学生人身伤害的，学校依法承担责任。')

add_h2(doc, '（六）申诉渠道')
doc.add_paragraph('家长对惩戒有异议，可通过以下渠道：与教师沟通；与班主任沟通；向德育处反映；向学生申诉委员会申诉（15日内）；向上级教育行政部门申诉。')

# 第四部分
add_h1(doc, '四、家校协同')
doc.add_paragraph('初中生的问题往往是"家校共育"的问题。')
add_bold_para(doc, '班主任要做到：')
doc.add_paragraph('• 每学期至少与每位家长进行一次面对面沟通或家访')
doc.add_paragraph('• 对有心理问题的学生，与家长共同关注')
doc.add_paragraph('• 对单亲家庭、留守儿童等特殊群体学生，给予更多关注')
doc.add_paragraph('• 定期召开家长会，通报学生在校表现')
add_bold_para(doc, '提醒家长：')
doc.add_paragraph('• 关注孩子的情绪变化')
doc.add_paragraph('• 控制孩子的手机使用时间')
doc.add_paragraph('• 保持与学校的沟通')

# 结语
add_h1(doc, '五、结语')
doc.add_paragraph('各位老师，初中教育是一项充满挑战但也充满意义的工作。我们面对的是一群正在成长的青少年，他们有时让人头疼，但更让人心疼。')

add_bold_para(doc, '行为规范的落地，关键是：')
doc.add_paragraph('• 把"管"变成"导"——理解青春期，引导而非压制')
doc.add_paragraph('• 把"要求"变成"方法"——告诉学生具体怎么做')
doc.add_paragraph('• 把"一个人"变成"一群人"——发挥同伴的正面影响')
doc.add_paragraph('• 把"一阵风"变成"常态化"——每天坚持')

add_bold_para(doc, '安全工作的关键，是：')
doc.add_paragraph('• 把工作做在前面——预防比处理重要')
doc.add_paragraph('• 把细节做到位——初中生活泼好动，事故往往出在细节')
doc.add_paragraph('• 把责任落到人——人人有事做、事事有人管')

add_bold_para(doc, '教育惩戒的关键，是：')
doc.add_paragraph('• 用在当用处——该管的时候要管')
doc.add_paragraph('• 用在适度处——考虑到初中生的心理特点')
doc.add_paragraph('• 用在爱护处——惩戒是为了教育，不是为了惩罚')
doc.add_paragraph('• 用在规范处——程序要对、记录要全')

doc.add_paragraph('新学期，新开始。希望这些方法能帮助大家把工作做得更轻松、更有效。初中三年是学生成长的关键时期，我们的每一句话、每一个举动，都可能影响他们的一生。让我们一起努力，用爱心、耐心和专业的方法，陪伴他们健康成长。')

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
