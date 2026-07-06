"""
装备评估指标文档生成器
生成包含五个核心评估指标及Java代码实现的Word文档
"""

from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn


def add_code_block(doc, code_text):
    """添加代码块到文档"""
    for line in code_text.strip().split('\n'):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = Pt(14)
        run = p.add_run(line)
        run.font.name = 'Consolas'
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(40, 40, 40)


def create_document():
    doc = Document()

    # 设置默认字体
    style = doc.styles['Normal']
    font = style.font
    font.name = '宋体'
    font.size = Pt(12)
    style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

    # 标题
    title = doc.add_heading('装备评估指标体系', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in title.runs:
        run.font.name = '黑体'
        run.font.size = Pt(22)
        run.font.color.rgb = RGBColor(0, 51, 102)
        run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

    # 副标题
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run('——核心指标概念与功能说明（含Java代码实现）')
    run.font.name = '楷体'
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(102, 102, 102)
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '楷体')

    doc.add_paragraph()  # 空行

    # 目录
    doc.add_heading('目  录', level=1)
    toc_items = [
        '一、概述',
        '二、先攻发射概率',
        '三、平均探测距离',
        '四、平均通信速率',
        '五、武器毁伤率',
        '六、敌我发现概率',
        '七、指标综合应用',
        '八、Java工具类完整实现',
    ]
    for item in toc_items:
        p = doc.add_paragraph(item, style='List Number')
        p.paragraph_format.space_after = Pt(6)

    doc.add_page_break()

    # ==================== 概述 ====================
    doc.add_heading('一、概述', level=1)
    doc.add_paragraph(
        '装备评估指标是衡量武器装备作战效能的重要量化依据。'
        '科学合理的指标体系能够为装备研制、采购决策和作战运用提供客观参考。'
        '本文档围绕五个核心指标进行阐述：先攻发射概率、平均探测距离、'
        '平均通信速率、武器毁伤率和敌我发现概率。'
    )
    doc.add_paragraph(
        '这些指标涵盖了侦察预警、指挥通信、火力打击等关键作战环节，'
        '构成了较为完整的装备效能评估框架。各指标之间相互关联、相互影响，'
        '共同决定了装备系统的整体作战能力。'
    )
    doc.add_paragraph(
        '本文档在阐述各指标概念与公式的基础上，提供了对应的Java代码实现，'
        '便于在仿真系统和评估软件中直接调用。'
    )

    doc.add_page_break()

    # ==================== 二、先攻发射概率 ====================
    doc.add_heading('二、先攻发射概率', level=1)

    doc.add_heading('2.1 概念定义', level=2)
    doc.add_paragraph(
        '先攻发射概率是指在交战过程中，己方装备能够先于敌方完成武器发射的'
        '可能性。该指标反映了装备在时间维度上的响应优势，是衡量"先敌开火"'
        '能力的核心参数。'
    )

    doc.add_heading('2.2 功能与意义', level=2)
    doc.add_paragraph(
        '先攻发射概率直接影响战场态势的主动权。在现代战争中，'
        '"先发制人"或"先敌开火"往往能够获得显著的战术优势。'
        '较高的先攻发射概率意味着：'
    )
    items = [
        '能够在敌方反应之前造成毁伤，降低己方受威胁程度',
        '打乱敌方作战节奏，掌握战场主动权',
        '提高己方生存概率，尤其是在对称对抗场景中',
    ]
    for item in items:
        doc.add_paragraph(item, style='List Bullet')

    doc.add_heading('2.3 计算公式', level=2)
    doc.add_paragraph(
        '先攻发射概率可简化表示为：'
    )
    formula = doc.add_paragraph()
    formula.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = formula.add_run(
        'P_先攻 = P_探测 × P_决策 × P_发射准备'
    )
    run.font.name = 'Consolas'
    run.font.size = Pt(12)
    run.bold = True

    doc.add_paragraph(
        '其中：P_探测为及时发现目标的概率；P_决策为指挥员做出开火决策的概率；'
        'P_发射准备为武器系统完成发射准备的概率。三个环节环环相扣，'
        '任一环节的概率降低都会导致整体先攻发射概率下降。'
    )

    doc.add_heading('2.4 Java代码实现', level=2)
    java_code = """
/**
 * 计算先攻发射概率
 * P_先攻 = P_探测 × P_决策 × P_发射准备
 *
 * @param pDetect  及时发现目标的概率 [0, 1]
 * @param pDecision 指挥员做出开火决策的概率 [0, 1]
 * @param pLaunch  武器系统完成发射准备的概率 [0, 1]
 * @return 先攻发射概率
 */
public static double calcFirstStrikeProbability(
        double pDetect, double pDecision, double pLaunch) {
    validateProbability(pDetect, "pDetect");
    validateProbability(pDecision, "pDecision");
    validateProbability(pLaunch, "pLaunch");
    return pDetect * pDecision * pLaunch;
}

/**
 * 计算多环节先攻发射概率（支持N个串联环节）
 *
 * @param probabilities 各环节概率数组
 * @return 先攻发射概率
 */
public static double calcFirstStrikeMultiStage(double[] probabilities) {
    double result = 1.0;
    for (int i = 0; i < probabilities.length; i++) {
        validateProbability(probabilities[i], "probabilities[" + i + "]");
        result *= probabilities[i];
    }
    return result;
}
"""
    add_code_block(doc, java_code)

    doc.add_page_break()

    # ==================== 三、平均探测距离 ====================
    doc.add_heading('三、平均探测距离', level=1)

    doc.add_heading('3.1 概念定义', level=2)
    doc.add_paragraph(
        '平均探测距离是指装备传感器（雷达、光电、声呐等）在特定条件下，'
        '能够可靠发现目标的平均距离。该指标综合反映了传感器的灵敏度、'
        '信号处理能力和环境适应性。'
    )

    doc.add_heading('3.2 功能与意义', level=2)
    doc.add_paragraph(
        '探测距离是装备态势感知能力的基础指标。更远的探测距离意味着：'
    )
    items = [
        '更长的预警时间，为决策和反应提供充裕的时间窗口',
        '更大的作战纵深，便于实施梯次防御或多层拦截',
        '更好的战场感知优势，实现"看得远、看得清"',
    ]
    for item in items:
        doc.add_paragraph(item, style='List Bullet')

    doc.add_heading('3.3 计算公式', level=2)
    doc.add_paragraph(
        '对于雷达系统，探测距离可简化表示为：'
    )
    formula = doc.add_paragraph()
    formula.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = formula.add_run(
        'R = (P_t × G² × λ² × σ)^(1/4) / (4π × S_min)^(1/4)'
    )
    run.font.name = 'Consolas'
    run.font.size = Pt(12)
    run.bold = True

    doc.add_paragraph(
        '其中：P_t为发射功率（W）；G为天线增益（倍数）；λ为工作波长（m）；'
        'σ为目标雷达截面积（m²）；S_min为最小可检测信号（W）。'
    )

    doc.add_heading('3.4 Java代码实现', level=2)
    java_code = """
/**
 * 计算雷达探测距离（简化的雷达方程）
 * R = (P_t * G^2 * λ^2 * σ / (4π * S_min))^(1/4)
 *
 * @param transmitPower 发射功率 P_t (W)
 * @param antennaGain   天线增益 G (倍数，非dB)
 * @param wavelength    工作波长 λ (m)
 * @param rcs           目标雷达截面积 σ (m²)
 * @param minSignal     最小可检测信号 S_min (W)
 * @return 探测距离 R (m)
 */
public static double calcRadarDetectionRange(
        double transmitPower, double antennaGain,
        double wavelength, double rcs, double minSignal) {
    if (transmitPower <= 0 || antennaGain <= 0 || wavelength <= 0
            || rcs <= 0 || minSignal <= 0) {
        throw new IllegalArgumentException("所有参数必须大于0");
    }
    double numerator = transmitPower * Math.pow(antennaGain, 2)
                     * Math.pow(wavelength, 2) * rcs;
    double denominator = 4 * Math.PI * minSignal;
    return Math.pow(numerator / denominator, 0.25);
}

/**
 * 计算多次探测的平均距离
 *
 * @param distances 多次探测距离测量值数组 (m)
 * @return 平均探测距离 (m)
 */
public static double calcAverageDetectionDistance(double[] distances) {
    if (distances == null || distances.length == 0) {
        throw new IllegalArgumentException("测量数据不能为空");
    }
    double sum = 0;
    for (double d : distances) {
        if (d < 0) {
            throw new IllegalArgumentException("探测距离不能为负值");
        }
        sum += d;
    }
    return sum / distances.length;
}
"""
    add_code_block(doc, java_code)

    doc.add_page_break()

    # ==================== 四、平均通信速率 ====================
    doc.add_heading('四、平均通信速率', level=1)

    doc.add_heading('4.1 概念定义', level=2)
    doc.add_paragraph(
        '平均通信速率是指装备通信系统在单位时间内能够成功传输的数据量，'
        '通常以比特每秒（bps）或千比特每秒（kbps）为单位。'
        '该指标反映了信息传输的效率和实时性。'
    )

    doc.add_heading('4.2 功能与意义', level=2)
    doc.add_paragraph(
        '通信速率是指挥信息系统效能的关键指标。在信息化战争中，'
        '高效的通信能力意味着：'
    )
    items = [
        '能够快速传输态势信息、目标数据和作战指令',
        '支撑多平台协同作战和网络化作战体系',
        '保障实时视频、图像等大数据量信息的传输',
        '提高指挥决策的时效性和准确性',
    ]
    for item in items:
        doc.add_paragraph(item, style='List Bullet')

    doc.add_heading('4.3 计算公式', level=2)
    doc.add_paragraph(
        '平均通信速率可表示为：'
    )
    formula = doc.add_paragraph()
    formula.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = formula.add_run(
        'R_avg = Σ(有效传输数据量_i) / Σ(传输时间_i)'
    )
    run.font.name = 'Consolas'
    run.font.size = Pt(12)
    run.bold = True

    doc.add_paragraph(
        '其中：有效传输数据量_i为第i次传输的成功数据量；传输时间_i为对应的'
        '传输耗时。该指标需在多种环境条件下测试取平均值，以反映实际使用中的'
        '通信能力。'
    )

    doc.add_heading('4.4 Java代码实现', level=2)
    java_code = """
/**
 * 计算平均通信速率
 * R_avg = Σ(dataAmount_i) / Σ(duration_i)
 *
 * @param dataAmountBytes 各次传输的有效数据量数组 (字节)
 * @param durationSeconds 各次传输的耗时数组 (秒)
 * @return 平均通信速率 (bps, 比特每秒)
 */
public static double calcAverageCommRate(
        double[] dataAmountBytes, double[] durationSeconds) {
    if (dataAmountBytes == null || durationSeconds == null
            || dataAmountBytes.length != durationSeconds.length
            || dataAmountBytes.length == 0) {
        throw new IllegalArgumentException("输入数据无效或长度不一致");
    }
    double totalBytes = 0;
    double totalSeconds = 0;
    for (int i = 0; i < dataAmountBytes.length; i++) {
        if (dataAmountBytes[i] < 0 || durationSeconds[i] <= 0) {
            throw new IllegalArgumentException(
                "第" + i + "组数据无效：数据量须>=0，耗时须>0");
        }
        totalBytes += dataAmountBytes[i];
        totalSeconds += durationSeconds[i];
    }
    // 字节转比特: 1 Byte = 8 bits
    return (totalBytes * 8) / totalSeconds;
}

/**
 * 计算有效吞吐率（排除重传和错误数据）
 *
 * @param totalBytes   总发送数据量 (字节)
 * @param errorBytes   错误/丢弃数据量 (字节)
 * @param durationSec  传输耗时 (秒)
 * @return 有效吞吐率 (bps)
 */
public static double calcEffectiveThroughput(
        double totalBytes, double errorBytes, double durationSec) {
    if (totalBytes < 0 || errorBytes < 0 || durationSec <= 0) {
        throw new IllegalArgumentException("参数无效");
    }
    if (errorBytes > totalBytes) {
        throw new IllegalArgumentException("错误数据量不能大于总数据量");
    }
    double effectiveBytes = totalBytes - errorBytes;
    return (effectiveBytes * 8) / durationSec;
}
"""
    add_code_block(doc, java_code)

    doc.add_page_break()

    # ==================== 五、武器毁伤率 ====================
    doc.add_heading('五、武器毁伤率', level=1)

    doc.add_heading('5.1 概念定义', level=2)
    doc.add_paragraph(
        '武器毁伤率是指单发或单次攻击对目标造成有效毁伤的概率。'
        '该指标综合反映了武器系统的精度、威力和可靠性，是衡量火力打击'
        '效能的核心参数。'
    )

    doc.add_heading('5.2 功能与意义', level=2)
    doc.add_paragraph(
        '毁伤率直接决定了火力打击的效果和弹药消耗量。较高的毁伤率意味着：'
    )
    items = [
        '用更少的弹药完成相同的作战任务，降低后勤保障压力',
        '减少附带毁伤，提高精确打击能力',
        '提高作战效率，缩短目标摧毁时间',
        '降低己方暴露风险，减少再次攻击的需要',
    ]
    for item in items:
        doc.add_paragraph(item, style='List Bullet')

    doc.add_heading('5.3 计算公式', level=2)
    doc.add_paragraph(
        '单发毁伤概率可表示为：'
    )
    formula = doc.add_paragraph()
    formula.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = formula.add_run(
        'P_k = P_命中 × P_毁伤|命中'
    )
    run.font.name = 'Consolas'
    run.font.size = Pt(12)
    run.bold = True

    doc.add_paragraph(
        '其中：P_命中为弹药命中目标的概率；P_毁伤|命中为命中后对目标造成有效'
        '毁伤的条件概率。多发齐射时，n发至少命中一发的概率为：'
    )
    formula2 = doc.add_paragraph()
    formula2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = formula2.add_run(
        'P_至少一发 = 1 - (1 - P_k)^n'
    )
    run.font.name = 'Consolas'
    run.font.size = Pt(12)
    run.bold = True

    doc.add_heading('5.4 Java代码实现', level=2)
    java_code = """
/**
 * 计算单发武器毁伤概率
 * P_k = P_hit * P_kill_given_hit
 *
 * @param pHit           命中目标的概率 [0, 1]
 * @param pKillGivenHit  命中后毁伤的条件概率 [0, 1]
 * @return 单发毁伤概率
 */
public static double calcSingleShotKillProb(
        double pHit, double pKillGivenHit) {
    validateProbability(pHit, "pHit");
    validateProbability(pKillGivenHit, "pKillGivenHit");
    return pHit * pKillGivenHit;
}

/**
 * 计算n发齐射至少命中一发的概率
 * P_at_least_one = 1 - (1 - P_k)^n
 *
 * @param singleKillProb 单发毁伤概率 [0, 1]
 * @param shotCount      射击次数 n (>= 1)
 * @return 至少一发命中的概率
 */
public static double calcMultiShotKillProb(
        double singleKillProb, int shotCount) {
    validateProbability(singleKillProb, "singleKillProb");
    if (shotCount < 1) {
        throw new IllegalArgumentException("射击次数必须>=1");
    }
    return 1 - Math.pow(1 - singleKillProb, shotCount);
}

/**
 * 计算达到指定毁伤概率所需的最少射击次数
 *
 * @param singleKillProb 单发毁伤概率
 * @param targetProb     目标毁伤概率
 * @return 最少射击次数
 */
public static int calcMinShotsForTarget(
        double singleKillProb, double targetProb) {
    validateProbability(singleKillProb, "singleKillProb");
    validateProbability(targetProb, "targetProb");
    if (singleKillProb == 0) return Integer.MAX_VALUE;
    // n >= log(1-target) / log(1-pk)
    double n = Math.log(1 - targetProb) / Math.log(1 - singleKillProb);
    return (int) Math.ceil(n);
}
"""
    add_code_block(doc, java_code)

    doc.add_page_break()

    # ==================== 六、敌我发现概率 ====================
    doc.add_heading('六、敌我发现概率', level=1)

    doc.add_heading('6.1 概念定义', level=2)
    doc.add_paragraph(
        '敌我发现概率是指在交战过程中，被敌方传感器发现和识别的可能性。'
        '该指标反映了己方装备的隐蔽性和生存能力，与探测距离构成一对'
        '相互制约的矛盾关系。'
    )

    doc.add_heading('6.2 功能与意义', level=2)
    doc.add_paragraph(
        '被发现概率越低，己方装备的生存概率越高。该指标的意义在于：'
    )
    items = [
        '评估装备的隐身性能和电磁隐蔽能力',
        '指导战术运用中的隐蔽机动和电磁管控',
        '为电子对抗和隐身设计提供量化依据',
        '与探测距离共同构成战场感知的"攻防对"',
    ]
    for item in items:
        doc.add_paragraph(item, style='List Bullet')

    doc.add_heading('6.3 计算公式', level=2)
    doc.add_paragraph(
        '敌我发现概率可简化表示为：'
    )
    formula = doc.add_paragraph()
    formula.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = formula.add_run(
        'P_发现 = f(雷达截面积, 信号特征, 环境杂波, 对方探测能力)'
    )
    run.font.name = 'Consolas'
    run.font.size = Pt(12)
    run.bold = True

    doc.add_paragraph(
        '其中：雷达截面积（RCS）越小，被发现概率越低；己方信号特征（电磁辐射、'
        '红外特征等）越弱，隐蔽性越好；环境杂波越强，越利于隐蔽；对方探测能力'
        '越强，被发现概率越高。实际计算通常采用概率模型进行综合评估。'
    )

    doc.add_heading('6.4 Java代码实现', level=2)
    java_code = """
/**
 * 计算被敌方发现概率（简化雷达探测模型）
 * 基于信噪比(SNR)计算发现概率
 *
 * @param targetRCS      己方目标RCS (m²)
 * @param enemyPower     敌方雷达发射功率 (W)
 * @param enemyGain      敌方天线增益 (倍数)
 * @param enemyWavelength 敌方雷达波长 (m)
 * @param distance       己方与敌方距离 (m)
 * @param clutterPower   环境杂波功率 (W)
 * @return 被发现概率 [0, 1]
 */
public static double calcDetectionProbByEnemy(
        double targetRCS, double enemyPower, double enemyGain,
        double enemyWavelength, double distance, double clutterPower) {
    if (targetRCS <= 0 || enemyPower <= 0 || enemyGain <= 0
            || enemyWavelength <= 0 || distance <= 0) {
        throw new IllegalArgumentException("物理参数必须大于0");
    }
    // 计算回波功率 (简化的雷达方程)
    double receivedPower = (enemyPower * Math.pow(enemyGain, 2)
            * Math.pow(enemyWavelength, 2) * targetRCS)
            / (Math.pow(4 * Math.PI, 2) * Math.pow(distance, 4));

    // 信噪比（含杂波）
    double snr = receivedPower / (clutterPower + 1e-20);

    // 基于SNR的经验发现概率模型（Swerling目标模型简化）
    // P_d ≈ 1 - exp(-SNR / threshold)
    double snrThreshold = 10.0; // 检测门限
    return 1 - Math.exp(-snr / snrThreshold);
}

/**
 * 综合隐蔽系数计算被发现概率
 * 考虑RCS、电磁辐射、红外特征、机动隐蔽等多因素
 *
 * @param rcsFactor      RCS隐蔽系数 [0, 1]，越小RCS越小
 * @param emFactor       电磁隐蔽系数 [0, 1]，越小辐射越弱
 * @param irFactor       红外隐蔽系数 [0, 1]，越小特征越弱
 * @param mobilityFactor 机动隐蔽系数 [0, 1]，越小越难追踪
 * @param enemyDetectCap 敌方探测能力系数 [0, 1]，越大探测越强
 * @return 被发现概率 [0, 1]
 */
public static double calc综合DetectionProb(
        double rcsFactor, double emFactor, double irFactor,
        double mobilityFactor, double enemyDetectCap) {
    // 加权综合隐蔽系数（权重可调）
    double w1 = 0.35, w2 = 0.25, w3 = 0.15, w4 = 0.25;
    double stealthIndex = w1 * rcsFactor + w2 * emFactor
            + w3 * irFactor + w4 * mobilityFactor;

    // 被发现概率 = 隐蔽系数 × 敌方探测能力
    double detectionProb = stealthIndex * enemyDetectCap;
    return Math.min(Math.max(detectionProb, 0.0), 1.0);
}

/**
 * 计算己方生存概率（与被发现概率互补）
 *
 * @param detectionProb 被发现概率
 * @return 生存概率
 */
public static double calcSurvivalProb(double detectionProb) {
    validateProbability(detectionProb, "detectionProb");
    return 1 - detectionProb;
}
"""
    add_code_block(doc, java_code)

    doc.add_page_break()

    # ==================== 七、指标综合应用 ====================
    doc.add_heading('七、指标综合应用', level=1)

    doc.add_heading('7.1 指标关联关系', level=2)
    doc.add_paragraph(
        '五个指标之间存在密切的关联关系，构成了一个有机整体：'
    )

    # 创建关联关系表格
    table = doc.add_table(rows=6, cols=3)
    table.style = 'Light Grid Accent 1'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers = ['指标', '关联指标', '关系说明']
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.bold = True

    data = [
        ['先攻发射概率', '探测距离、通信速率', '探测距离远→发现早→先攻概率高'],
        ['平均探测距离', '敌我发现概率', '探测距离与被发现概率构成攻防对'],
        ['平均通信速率', '先攻发射概率', '通信越快→指挥越及时→先攻概率高'],
        ['武器毁伤率', '先攻发射概率', '先攻+高毁伤率→打击效果最大化'],
        ['敌我发现概率', '平均探测距离', '被发现概率低→生存率高→持续作战'],
    ]

    for row_idx, row_data in enumerate(data, 1):
        for col_idx, text in enumerate(row_data):
            table.rows[row_idx].cells[col_idx].text = text

    doc.add_paragraph()

    doc.add_heading('7.2 综合评估建议', level=2)
    doc.add_paragraph(
        '在实际评估中，建议采用以下方法：'
    )
    items = [
        '权重分配法：根据作战任务特点，为各指标分配不同权重',
        '阈值设定法：为各指标设定最低达标阈值，不达标则整体不合格',
        '综合指数法：将各指标归一化后加权求和，得到综合效能指数',
        '作战仿真法：通过模拟对抗验证各指标的实际贡献',
    ]
    for item in items:
        doc.add_paragraph(item, style='List Bullet')

    doc.add_heading('7.3 应用场景', level=2)

    table2 = doc.add_table(rows=4, cols=3)
    table2.style = 'Light Grid Accent 1'
    table2.alignment = WD_TABLE_ALIGNMENT.CENTER

    headers2 = ['应用场景', '重点关注指标', '应用说明']
    for i, header in enumerate(headers2):
        cell = table2.rows[0].cells[i]
        cell.text = header
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.bold = True

    data2 = [
        ['装备论证', '全部指标', '全面评估，为立项提供依据'],
        ['装备试验', '武器毁伤率、探测距离', '重点验证核心战术技术指标'],
        ['作战运用', '先攻概率、通信速率', '关注实战中的时效性和协同能力'],
    ]

    for row_idx, row_data in enumerate(data2, 1):
        for col_idx, text in enumerate(row_data):
            table2.rows[row_idx].cells[col_idx].text = text

    doc.add_page_break()

    # ==================== 八、Java工具类完整实现 ====================
    doc.add_heading('八、Java工具类完整实现', level=1)
    doc.add_paragraph(
        '以下为完整的Java工具类代码，包含参数校验、异常处理和完整的文档注释，'
        '可直接在评估系统中使用。'
    )

    java_full_class = """
package com.military.evaluation;

/**
 * 装备评估指标计算器
 * 提供五个核心评估指标的计算方法：
 * 1. 先攻发射概率
 * 2. 平均探测距离
 * 3. 平均通信速率
 * 4. 武器毁伤率
 * 5. 敌我发现概率
 *
 * @author 装备评估系统
 * @version 1.0
 */
public class EquipmentEvaluationUtil {

    // ==================== 参数校验 ====================

    /**
     * 校验概率值是否在 [0, 1] 范围内
     */
    private static void validateProbability(double value, String paramName) {
        if (value < 0.0 || value > 1.0) {
            throw new IllegalArgumentException(
                paramName + " 必须在 [0, 1] 范围内，当前值: " + value);
        }
    }

    // ==================== 1. 先攻发射概率 ====================

    /**
     * 计算先攻发射概率
     * P_先攻 = P_探测 × P_决策 × P_发射准备
     *
     * @param pDetect    及时发现目标的概率 [0, 1]
     * @param pDecision  指挥员做出开火决策的概率 [0, 1]
     * @param pLaunch    武器系统完成发射准备的概率 [0, 1]
     * @return 先攻发射概率
     */
    public static double calcFirstStrikeProbability(
            double pDetect, double pDecision, double pLaunch) {
        validateProbability(pDetect, "pDetect");
        validateProbability(pDecision, "pDecision");
        validateProbability(pLaunch, "pLaunch");
        return pDetect * pDecision * pLaunch;
    }

    /**
     * 计算多环节串联先攻发射概率
     *
     * @param probabilities 各环节概率数组
     * @return 先攻发射概率
     */
    public static double calcFirstStrikeMultiStage(double[] probabilities) {
        if (probabilities == null || probabilities.length == 0) {
            throw new IllegalArgumentException("概率数组不能为空");
        }
        double result = 1.0;
        for (int i = 0; i < probabilities.length; i++) {
            validateProbability(probabilities[i],
                "probabilities[" + i + "]");
            result *= probabilities[i];
        }
        return result;
    }

    // ==================== 2. 平均探测距离 ====================

    /**
     * 计算雷达探测距离（简化的雷达方程）
     * R = (P_t * G^2 * λ^2 * σ / (4π * S_min))^(1/4)
     *
     * @param transmitPower 发射功率 P_t (W)
     * @param antennaGain   天线增益 G (倍数)
     * @param wavelength    工作波长 λ (m)
     * @param rcs           目标雷达截面积 σ (m²)
     * @param minSignal     最小可检测信号 S_min (W)
     * @return 探测距离 R (m)
     */
    public static double calcRadarDetectionRange(
            double transmitPower, double antennaGain,
            double wavelength, double rcs, double minSignal) {
        if (transmitPower <= 0 || antennaGain <= 0 || wavelength <= 0
                || rcs <= 0 || minSignal <= 0) {
            throw new IllegalArgumentException("所有参数必须大于0");
        }
        double num = transmitPower * Math.pow(antennaGain, 2)
                   * Math.pow(wavelength, 2) * rcs;
        double den = 4 * Math.PI * minSignal;
        return Math.pow(num / den, 0.25);
    }

    /**
     * 计算多次探测的平均距离
     *
     * @param distances 多次探测距离测量值数组 (m)
     * @return 平均探测距离 (m)
     */
    public static double calcAverageDetectionDistance(double[] distances) {
        if (distances == null || distances.length == 0) {
            throw new IllegalArgumentException("测量数据不能为空");
        }
        double sum = 0;
        for (double d : distances) {
            if (d < 0) {
                throw new IllegalArgumentException("探测距离不能为负值");
            }
            sum += d;
        }
        return sum / distances.length;
    }

    // ==================== 3. 平均通信速率 ====================

    /**
     * 计算平均通信速率
     * R_avg = Σ(dataAmount_i) / Σ(duration_i)
     *
     * @param dataAmountBytes 各次传输的有效数据量数组 (字节)
     * @param durationSeconds 各次传输的耗时数组 (秒)
     * @return 平均通信速率 (bps)
     */
    public static double calcAverageCommRate(
            double[] dataAmountBytes, double[] durationSeconds) {
        if (dataAmountBytes == null || durationSeconds == null
                || dataAmountBytes.length != durationSeconds.length
                || dataAmountBytes.length == 0) {
            throw new IllegalArgumentException("输入数据无效或长度不一致");
        }
        double totalBytes = 0;
        double totalSeconds = 0;
        for (int i = 0; i < dataAmountBytes.length; i++) {
            if (dataAmountBytes[i] < 0 || durationSeconds[i] <= 0) {
                throw new IllegalArgumentException(
                    "第" + i + "组数据无效");
            }
            totalBytes += dataAmountBytes[i];
            totalSeconds += durationSeconds[i];
        }
        return (totalBytes * 8) / totalSeconds;
    }

    /**
     * 计算有效吞吐率（排除重传和错误数据）
     *
     * @param totalBytes   总发送数据量 (字节)
     * @param errorBytes   错误/丢弃数据量 (字节)
     * @param durationSec  传输耗时 (秒)
     * @return 有效吞吐率 (bps)
     */
    public static double calcEffectiveThroughput(
            double totalBytes, double errorBytes, double durationSec) {
        if (totalBytes < 0 || errorBytes < 0 || durationSec <= 0) {
            throw new IllegalArgumentException("参数无效");
        }
        if (errorBytes > totalBytes) {
            throw new IllegalArgumentException(
                "错误数据量不能大于总数据量");
        }
        return ((totalBytes - errorBytes) * 8) / durationSec;
    }

    // ==================== 4. 武器毁伤率 ====================

    /**
     * 计算单发武器毁伤概率
     * P_k = P_hit * P_kill_given_hit
     *
     * @param pHit          命中目标的概率 [0, 1]
     * @param pKillGivenHit 命中后毁伤的条件概率 [0, 1]
     * @return 单发毁伤概率
     */
    public static double calcSingleShotKillProb(
            double pHit, double pKillGivenHit) {
        validateProbability(pHit, "pHit");
        validateProbability(pKillGivenHit, "pKillGivenHit");
        return pHit * pKillGivenHit;
    }

    /**
     * 计算n发齐射至少命中一发的概率
     * P_at_least_one = 1 - (1 - P_k)^n
     *
     * @param singleKillProb 单发毁伤概率 [0, 1]
     * @param shotCount      射击次数 n (>= 1)
     * @return 至少一发命中的概率
     */
    public static double calcMultiShotKillProb(
            double singleKillProb, int shotCount) {
        validateProbability(singleKillProb, "singleKillProb");
        if (shotCount < 1) {
            throw new IllegalArgumentException("射击次数必须>=1");
        }
        return 1 - Math.pow(1 - singleKillProb, shotCount);
    }

    /**
     * 计算达到指定毁伤概率所需的最少射击次数
     *
     * @param singleKillProb 单发毁伤概率
     * @param targetProb     目标毁伤概率
     * @return 最少射击次数
     */
    public static int calcMinShotsForTarget(
            double singleKillProb, double targetProb) {
        validateProbability(singleKillProb, "singleKillProb");
        validateProbability(targetProb, "targetProb");
        if (singleKillProb == 0) return Integer.MAX_VALUE;
        double n = Math.log(1 - targetProb)
                 / Math.log(1 - singleKillProb);
        return (int) Math.ceil(n);
    }

    // ==================== 5. 敌我发现概率 ====================

    /**
     * 计算被敌方发现概率（简化雷达探测模型）
     *
     * @param targetRCS       己方目标RCS (m²)
     * @param enemyPower      敌方雷达发射功率 (W)
     * @param enemyGain       敌方天线增益 (倍数)
     * @param enemyWavelength 敌方雷达波长 (m)
     * @param distance        己方与敌方距离 (m)
     * @param clutterPower    环境杂波功率 (W)
     * @return 被发现概率 [0, 1]
     */
    public static double calcDetectionProbByEnemy(
            double targetRCS, double enemyPower, double enemyGain,
            double enemyWavelength, double distance,
            double clutterPower) {
        if (targetRCS <= 0 || enemyPower <= 0 || enemyGain <= 0
                || enemyWavelength <= 0 || distance <= 0) {
            throw new IllegalArgumentException("物理参数必须大于0");
        }
        double rxPower = (enemyPower * Math.pow(enemyGain, 2)
                * Math.pow(enemyWavelength, 2) * targetRCS)
                / (Math.pow(4 * Math.PI, 2) * Math.pow(distance, 4));
        double snr = rxPower / (clutterPower + 1e-20);
        double snrThreshold = 10.0;
        return 1 - Math.exp(-snr / snrThreshold);
    }

    /**
     * 综合隐蔽系数计算被发现概率
     *
     * @param rcsFactor       RCS隐蔽系数 [0, 1]
     * @param emFactor        电磁隐蔽系数 [0, 1]
     * @param irFactor        红外隐蔽系数 [0, 1]
     * @param mobilityFactor  机动隐蔽系数 [0, 1]
     * @param enemyDetectCap  敌方探测能力系数 [0, 1]
     * @return 被发现概率 [0, 1]
     */
    public static double calc综合DetectionProb(
            double rcsFactor, double emFactor, double irFactor,
            double mobilityFactor, double enemyDetectCap) {
        double w1 = 0.35, w2 = 0.25, w3 = 0.15, w4 = 0.25;
        double stealthIndex = w1 * rcsFactor + w2 * emFactor
                + w3 * irFactor + w4 * mobilityFactor;
        double prob = stealthIndex * enemyDetectCap;
        return Math.min(Math.max(prob, 0.0), 1.0);
    }

    /**
     * 计算己方生存概率
     *
     * @param detectionProb 被发现概率
     * @return 生存概率
     */
    public static double calcSurvivalProb(double detectionProb) {
        validateProbability(detectionProb, "detectionProb");
        return 1 - detectionProb;
    }

    // ==================== 使用示例 ====================

    /**
     * 示例方法：演示各指标的计算
     */
    public static void main(String[] args) {
        System.out.println("========== 装备评估指标计算示例 ==========");

        // 1. 先攻发射概率
        double pFirstStrike = calcFirstStrikeProbability(0.9, 0.85, 0.95);
        System.out.printf("先攻发射概率: %.4f (45.57%%)%n",
            pFirstStrike, pFirstStrike * 100);

        // 2. 雷达探测距离
        double range = calcRadarDetectionRange(
            100000, 100, 0.03, 10.0, 1e-13);
        System.out.printf("雷达探测距离: %.2f m%n", range);

        // 3. 平均通信速率
        double[] dataAmounts = {1024, 2048, 512, 4096};
        double[] durations = {0.1, 0.2, 0.05, 0.4};
        double commRate = calcAverageCommRate(dataAmounts, durations);
        System.out.printf("平均通信速率: %.2f bps (%.2f kbps)%n",
            commRate, commRate / 1000);

        // 4. 武器毁伤率
        double pKill = calcSingleShotKillProb(0.8, 0.9);
        double pMulti = calcMultiShotKillProb(pKill, 3);
        System.out.printf("单发毁伤率: %.4f%n", pKill);
        System.out.printf("3发至少命中1发: %.4f%n", pMulti);

        // 5. 敌我发现概率
        double pDetected = calcDetectionProbByEnemy(
            10.0, 200000, 200, 0.05, 50000, 1e-10);
        System.out.printf("被敌方发现概率: %.4f%n", pDetected);
        System.out.printf("己方生存概率: %.4f%n",
            calcSurvivalProb(pDetected));
    }
}
"""
    add_code_block(doc, java_full_class)

    # 保存文档
    import os
    output_path = 'd:/project/ai/vs/test/装备评估指标体系_含Java代码.docx'
    # 如果文件已存在则先删除
    if os.path.exists(output_path):
        os.remove(output_path)
    doc.save(output_path)
    print(f'文档已生成: {output_path}')
    return output_path


if __name__ == '__main__':
    create_document()
