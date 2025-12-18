import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.colors as mcolors
import time
import sys

# ================== 1. 配置与字体设置 ==================
API_KEY = 'YOUR_API_KEY_HERE' # 请替换为你自己的 Key

# 设置中文字体
if sys.platform.startswith('darwin'):
    plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
elif sys.platform.startswith('win'):
    plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

# --- 核心：中英文名称映射字典 ---
NAME_MAPPING = {
    'CUUR0000SAF111': '谷物和烘焙食品 (Cereals and bakery products)',
    'CUUR0000SAF112': '肉类、家禽、鱼类和蛋类 (Meats, poultry, fish, and eggs)',
    'CUUR0000SAF1121': '肉类、家禽和鱼类 (Meats, poultry, and fish)',
    'CUUR0000SAF113': '水果和蔬菜 (Fruits and vegetables)',
    'CUUR0000SAF1131': '新鲜水果和蔬菜 (Fresh fruits and vegetables)',
    'CUUR0000SAF114': '非酒精饮料和饮料材料 (Nonalcoholic beverages and beverage materials)',
    'CUUR0000SAF115': '其他家庭食品 (Other food at home)',
    'CUUR0000SEEB01': '大学学费和杂费 (College tuition and fees)',
    'CUUR0000SEEB02': '中小学学费和杂费 (Elementary and high school tuition and fees)',
    'CUUR0000SEEB03': '日托和学前教育 (Day care and preschool)',
    'CUUR0000SEEB04': '技术和商学院学费 (Technical and business school tuition and fees)',
    'CUUR0000SEEC01': '邮资 (Postage)',
    'CUUR0000SEEC02': '快递服务 (Delivery services)',
    'CUUR0000SEED': '电话服务 (Telephone services)',
    'CUUR0000SEED03': '无线电话服务 (Wireless telephone services)',
    'CUUR0000SEED04': '住宅电话服务 (Residential telephone services)',
    'CUUR0000SEEE01': '电脑、外围设备和智能家居助手 (Computers, peripherals, and smart home assistants)',
    'CUUR0000SEEE02': '电脑软件和配件 (Computer software and accessories)',
    'CUUR0000SEEE03': '互联网服务和电子信息提供商 (Internet services and electronic information providers)',
    'CUUR0000SEEE04': '电话硬件、计算器和其他消费信息产品 (Telephone hardware, calculators, and other consumer information items)',
    'CUUR0000SEFA': '谷物和谷物制品 (Cereals and cereal products)',
    'CUUR0000SEFB': '烘焙产品 (Bakery products)',
    'CUUR0000SEFH': '鸡蛋 (Eggs)',
    'CUUR0000SEFJ01': '牛奶 (Milk)',
    'CUUR0000SEFJ02': '奶酪及相关产品 (Cheese and related products)',
    'CUUR0000SEFJ03': '冰淇淋及相关产品 (Ice cream and related products)',
    'CUUR0000SEFJ04': '其他乳制品 (Other dairy and related products)',
    'CUUR0000SEFM': '加工水果和蔬菜 (Processed fruits and vegetables)',
    'CUUR0000SEFN': '果汁和非酒精饮料 (Juices and nonalcoholic drinks)',
    'CUUR0000SEFP': '饮料材料（含咖啡和茶）(Beverage materials including coffee and tea)',
    'CUUR0000SEFR': '糖和甜食 (Sugar and sweets)',
    'CUUR0000SEFS': '油脂 (Fats and oils)',
    'CUUR0000SEFT': '其他食品 (Other foods)',
    'CUUR0000SEFV01': '全方位服务餐点和小吃 (Full service meals and snacks)',
    'CUUR0000SEFV02': '有限服务餐点和小吃 (Limited service meals and snacks)',
    'CUUR0000SEFV03': '员工食堂和学校食品 (Food at employee sites and schools)',
    'CUUR0000SEFV04': '自动售货机和流动摊贩食品 (Food from vending machines and mobile vendors)',
    'CUUR0000SEFV05': '其他外出就餐食品 (Other food away from home)',
    'CUUR0000SEFW': '居家酒精饮料 (Alcoholic beverages at home)',
    'CUUR0000SEFW01': '居家啤酒和麦芽饮料 (Beer, ale, and other malt beverages at home)',
    'CUUR0000SEFW02': '居家蒸馏酒 (Distilled spirits at home)',
    'CUUR0000SEFW03': '居家葡萄酒 (Wine at home)',
    'CUUR0000SEFX': '外出酒精饮料 (Alcoholic beverages away from home)',
    'CUUR0000SEGB01': '头发、牙科、剃须等个人护理用品 (Hair, dental, shaving, and misc personal care)',
    'CUUR0000SEGB02': '化妆品、香水和沐浴制剂 (Cosmetics, perfume, bath preparations)',
    'CUUR0000SEGC01': '理发和其他个人护理服务 (Haircuts and other personal care services)',
    'CUUR0000SEGD01': '法律服务 (Legal services)',
    'CUUR0000SEGD02': '丧葬费用 (Funeral expenses)',
    'CUUR0000SEGD03': '洗衣和干洗服务 (Laundry and dry cleaning services)',
    'CUUR0000SEGD04': '服装服务 (Apparel services)',
    'CUUR0000SEGD05': '金融服务 (Financial services)',
    'CUUR0000SEHB01': '学校住宿（不含膳食）(Housing at school, excluding board)',
    'CUUR0000SEHB02': '其他外出住宿 (Other lodging away from home)',
    'CUUR0000SEHC01': '业主等价租金 (Owners equivalent rent of primary residence)',
    'CUUR0000SEHE': '燃油和其他燃料 (Fuel oil and other fuels)',
    'CUUR0000SEHE01': '燃油 (Fuel oil)',
    'CUUR0000SEHE02': '丙烷、煤油和木柴 (Propane, kerosene, and firewood)',
    'CUUR0000SEHF': '能源服务 (Energy services)',
    'CUUR0000SEHF01': '电力 (Electricity)',
    'CUUR0000SEHF02': '管道燃气服务 (Utility (piped) gas service)',
    'CUUR0000SEHG01': '水和污水处理维护 (Water and sewerage maintenance)',
    'CUUR0000SEHG02': '垃圾收集 (Garbage and trash collection)',
    'CUUR0000SEHH01': '地板覆盖物 (Floor coverings)',
    'CUUR0000SEHH02': '窗户覆盖物 (Window coverings)',
    'CUUR0000SEHH03': '其他亚麻制品 (Other linens)',
    'CUUR0000SEHJ01': '卧室家具 (Bedroom furniture)',
    'CUUR0000SEHJ02': '客厅、厨房和餐厅家具 (Living room, kitchen, and dining furniture)',
    'CUUR0000SEHJ03': '其他家具 (Other furniture)',
    'CUUR0000SEHK01': '主要家电 (Major appliances)',
    'CUUR0000SEHK02': '其他家电 (Other appliances)',
    'CUUR0000SEHL01': '钟表、灯具和装饰品 (Clocks, lamps, and decorator items)',
    'CUUR0000SEHL02': '室内植物和花卉 (Indoor plants and flowers)',
    'CUUR0000SEHL03': '餐具和扁平餐具 (Dishes and flatware)',
    'CUUR0000SEHL04': '非电动炊具和餐具 (Nonelectric cookware and tableware)',
    'CUUR0000SEHM01': '工具、五金和用品 (Tools, hardware and supplies)',
    'CUUR0000SEHM02': '户外设备和用品 (Outdoor equipment and supplies)',
    'CUUR0000SEHN01': '家用清洁产品 (Household cleaning products)',
    'CUUR0000SEHN02': '家用纸制品 (Household paper products)',
    'CUUR0000SEHN03': '各种家庭用品 (Miscellaneous household products)',
    'CUUR0000SEHP01': '家政服务 (Domestic services)',
    'CUUR0000SEHP02': '园艺和草坪护理服务 (Gardening and lawncare services)',
    'CUUR0000SEHP03': '搬家、仓储和货运费用 (Moving, storage, freight expense)',
    'CUUR0000SEHP04': '家庭用品修理 (Repair of household items)',
    'CUUR0000SEMC01': '医生服务 (Physicians services)',
    'CUUR0000SEMC02': '牙科服务 (Dental services)',
    'CUUR0000SEMC03': '眼镜和眼部护理 (Eyeglasses and eye care)',
    'CUUR0000SEMC04': '其他医疗专业人员服务 (Services by other medical professionals)',
    'CUUR0000SEMD01': '医院服务 (Hospital services)',
    'CUUR0000SEMD02': '疗养院和成人日间照料 (Nursing homes and adult day services)',
    'CUUR0000SEMD03': '居家照顾病人和老人 (Care of invalids and elderly at home)',
    'CUUR0000SEMF01': '处方药 (Prescription drugs)',
    'CUUR0000SEMF02': '非处方药 (Nonprescription drugs)',
    'CUUR0000SETA01': '新车 (New vehicles)',
    'CUUR0000SETA02': '二手车和卡车 (Used cars and trucks)',
    'CUUR0000SETA03': '租赁汽车和卡车 (Leased cars and trucks)',
    'CUUR0000SETA04': '汽车和卡车租赁 (Car and truck rental)',
    'CUUR0000SETB01': '汽油（各类）(Gasoline (all types))',
    'CUUR0000SETB02': '其他机动车燃料 (Other motor fuels)',
    'CUUR0000SETC01': '轮胎 (Tires)',
    'CUUR0000SETC02': '除轮胎外的车辆配件 (Vehicle accessories other than tires)',
    'CUUR0000SETD01': '机动车车身工作 (Motor vehicle body work)',
    'CUUR0000SETD02': '机动车维护和保养 (Motor vehicle maintenance and servicing)',
    'CUUR0000SETD03': '机动车修理 (Motor vehicle repair)',
    'CUUR0000SETF01': '州注册和许可费 (State registration and license fees)',
    'CUUR0000SETF03': '停车和其他费用 (Parking and other fees)',
    'CUUR0000SS31022': '视频光盘和其他媒体 (Video discs and other media)',
    'CUUR0000SS31023': '视频游戏硬件和软件 (Video game hardware and software)',
    'CUUR0000SS33032': '文具和礼品包装 (Stationery and gift wrap)',
    'CUUR0000SS53021': '城际巴士票价 (Intercity bus fare)',
    'CUUR0000SS53022': '城际火车票价 (Intercity train fare)',
    'CUUR0000SS53023': '船票 (Ship fare)',
    'CUUR0000SS53031': '市内公共交通 (Intracity mass transit)',
    'CUUR0000SS5702': '住院医院服务 (Inpatient hospital services)',
    'CUUR0000SS5703': '门诊医院服务 (Outpatient hospital services)',
    'CUUR0000SS61011': '玩具和爱好 (Toys and hobbies)',
    'CUUR0000SS61021': '胶卷和摄影用品 (Film and photographic supplies)',
    'CUUR0000SS61023': '摄影设备 (Photographic equipment)',
    'CUUR0000SS61031': '宠物食品和零食 (Pet food and treats)',
    'CUUR0000SS61032': '购买宠物和宠物用品 (Purchase of pets and pet supplies)',
    'CUUR0000SS62031': '电影、剧院和音乐会 (Movies, theaters, and concerts)',
    'CUUR0000SS62032': '体育赛事门票 (Sporting events admissions)',
    'CUUR0000SS62051': '摄影师费用 (Photographer fees)',
    'CUUR0000SS62052': '照片冲洗 (Photo Processing)',
    'CUUR0000SS62053': '宠物服务 (Pet services)',
    'CUUR0000SS62054': '兽医服务 (Veterinarian services)',
    'CUUR0000SS62055': '订阅视频和视频游戏 (Subscription video and video games)',
    'CUUR0000SSEA011': '大学教科书 (College textbooks)',
    'CUUR0000SSEE041': '智能手机 (Smartphones)',
    'CUUR0000SSFV031A': '学校食品 (Food at schools)',
    'CUUR0000SSGE013': '婴儿设备 (Infants equipment)',
    'CUUR0000SSHJ031': '婴儿家具 (Infants furniture)',
    'CUUR0000SEAC': '牛肉和小牛肉 (Beef and veal)',
    'CUUR0000SERA': '门票收入 (Admissions)',
    'CUUR0000SETG01': '机票 (Airline fares)'
}

# ================== 2. 真实数据提取与处理 ==================

def fetch_bls_data(series_ids):
    url = 'https://api.bls.gov/publicAPI/v2/timeseries/data/'
    payload = {
        "seriesid": series_ids,
        "startyear": "2024",
        "endyear": "2025",
        "registrationkey": API_KEY
    }
    try:
        r = requests.post(url, json=payload, timeout=20)
        return r.json()
    except Exception as e:
        print(f"请求异常: {e}")
        return None

def process_trend_data():
    all_ids = list(NAME_MAPPING.keys())
    batch_size = 50
    processed_list = []

    print(f"开始提取真实趋势数据，共 {len(all_ids)} 个分项...")
    start_time = time.time()

    for i in range(0, len(all_ids), batch_size):
        batch = all_ids[i : i + batch_size]
        print(f"正在处理第 {i+1} - {min(i+batch_size, len(all_ids))} 个...")
        data = fetch_bls_data(batch)
        
        if data and data.get('status') == 'REQUEST_SUCCEEDED':
            for series in data['Results']['series']:
                s_id = series['seriesID']
                # 使用映射字典获取中英文名称
                name = NAME_MAPPING.get(s_id, s_id)
                points = series['data']
                
                if not points: continue
                
                df_p = pd.DataFrame(points)
                df_p['value'] = pd.to_numeric(df_p['value'], errors='coerce')
                
                yoy_trend = []
                for m in range(1, 13):
                    period = f"M{m:02d}"
                    curr_row = df_p[(df_p['year'] == '2025') & (df_p['period'] == period)]
                    prev_row = df_p[(df_p['year'] == '2024') & (df_p['period'] == period)]
                    
                    if not curr_row.empty and not prev_row.empty:
                        curr_v = curr_row['value'].values[0]
                        prev_v = prev_row['value'].values[0]
                        if pd.notnull(curr_v) and pd.notnull(prev_v) and prev_v != 0:
                            val = ((curr_v / prev_v) - 1) * 100
                            yoy_trend.append(round(val, 2))
                
                if yoy_trend:
                    processed_list.append({
                        '项目名称': name,
                        '最新同比(%)': yoy_trend[-1],
                        'Trend_Data': yoy_trend
                    })
        else:
            msg = data.get('message') if data else "无响应"
            print(f"批次请求失败: {msg}")
            
        time.sleep(0.5) # 温和请求
    
    print(f"数据提取完成，耗时 {time.time() - start_time:.1f} 秒。")
    return pd.DataFrame(processed_list)

# --- 执行提取并增加检查 ---
raw_df = process_trend_data()

if raw_df.empty:
    print("\n错误：未提取到任何有效数据点。请检查网络或 API Key。")
    sys.exit()

# 筛选并排序
df_top = raw_df.sort_values('最新同比(%)', ascending=False).head(5)
df_bottom = raw_df.sort_values('最新同比(%)', ascending=True).head(5)

print(f"成功处理 {len(raw_df)} 项数据。准备绘图...")

# ================== 3. "Nano Banana" 风格绘图逻辑 ==================

def apply_nano_banana_style(ax, row_data, rank_idx, is_top):
    """
    应用清新现代的 "Nano Banana" 风格绘制单个数据卡片
    """
    # --- 1. 卡片容器样式 ---
    ax.set_facecolor('none') # 透明背景，透出画布底色
    for spine in ax.spines.values():
        spine.set_visible(False)
    
    # 使用 FancyBboxPatch 绘制真正的圆角卡片背景
    # zorder=-1 确保它在所有绘图元素下方
    card_bg = patches.FancyBboxPatch((0, 0.02), 1, 0.96, transform=ax.transAxes, 
                                     boxstyle="round,pad=0.02,rounding_size=0.05",
                                     facecolor='white', edgecolor='#E0E0E0', 
                                     linewidth=1, zorder=-1, clip_on=False)
    ax.add_patch(card_bg)
    
    # 隐藏刻度
    ax.tick_params(left=False, labelleft=False, bottom=False, labelbottom=False)

    # --- 2. 数据准备 ---
    name = row_data['项目名称']
    latest_val = row_data['最新同比(%)']
    trend = row_data['Trend_Data']
    x = np.arange(len(trend))

    # --- 3. 颜色主题定义 ---
    if is_top:
        # 暖橙红色系，代表上涨、热度
        line_color = '#FF5722' # Deep Orange
        fill_color_start = '#FFAB91' # Lighter Orange
        text_color = '#BF360C' # Darker Orange for text
    else:
        # 清透蓝绿色系，代表下跌、冷静
        line_color = '#009688' # Teal
        fill_color_start = '#80CBC4' # Lighter Teal
        text_color = '#00695C' # Darker Teal for text

    # --- 4. 绘制 Sparkline (折线图) ---
    # 创建渐变填充 (用纯色半透明模拟)
    ax.fill_between(x, trend, min(trend) - (max(trend)-min(trend))*0.1, color=fill_color_start, alpha=0.25)
    
    # 绘制更粗、更平滑的主线
    ax.plot(x, trend, color=line_color, linewidth=3, alpha=0.9, zorder=2)
    
    # 标记起点（小空心圆）和终点（大实心圆+白边）
    ax.plot(x[0], trend[0], marker='o', markersize=6, color='white', markeredgecolor=line_color, markeredgewidth=2, zorder=3)
    ax.plot(x[-1], trend[-1], marker='o', markersize=10, color=line_color, markeredgecolor='white', markeredgewidth=2.5, zorder=4)

    # --- 5. 添加文本信息 ---
    # 排名与名称
    rank_text = f"{rank_idx + 1}"
    ax.text(-0.08, 0.5, rank_text, transform=ax.transAxes, fontsize=16, fontweight='bold', color='#9E9E9E', ha='right', va='center')
    # 名称可能较长，设置换行和字体大小
    ax.text(-0.05, 0.5, name, transform=ax.transAxes, fontsize=12, fontweight='medium', color='#333333', ha='left', va='center', wrap=True)
    
    # 最新数值 (带背景胶囊)
    val_text = f"{latest_val:+.1f}%"
    # 创建胶囊背景
    bbox_props = dict(boxstyle="round,pad=0.4,rounding_size=0.5", fc=line_color, ec="none", alpha=0.15)
    ax.text(1.08, 0.5, val_text, transform=ax.transAxes, fontsize=18, fontweight='bold', 
            color=text_color, ha='right', va='center', bbox=bbox_props)

    # --- 6. 添加极值标签 (仅最高和最低) ---
    ymin, ymax = min(trend), max(trend)
    if len(trend) > 2 and (ymax - ymin) > 1: # 数据点太少或波动太小就不标了
        ax.text(x[np.argmax(trend)], ymax + (ymax-ymin)*0.05, f"{ymax:.1f}", fontsize=9, color=line_color, ha='center', va='bottom', fontweight='bold')
        ax.text(x[np.argmin(trend)], ymin - (ymax-ymin)*0.05, f"{ymin:.1f}", fontsize=9, color=line_color, ha='center', va='top', fontweight='bold')

    # 设置 Y 轴范围，留出空白
    ax.set_ylim(ymin - (ymax-ymin)*0.2, ymax + (ymax-ymin)*0.25)


# ================== 4. 主图画布构建 ==================

# 采用柔和的奶油色背景
fig = plt.figure(figsize=(12, 18), facecolor='#FFFBE6') # Creamy background

# 使用 GridSpec 布局：标题 + (Top5 + 间隔) + (Bottom5 + 间隔) + 页脚
# 修复后的行数比例：1(标题) + 5(Top项目) + 2(中间间隔) + 5(Bottom项目) + 1(页脚) = 14
gs = fig.add_gridspec(14, 1, height_ratios=[0.8] + [1.2]*5 + [0.6, 0.6] + [1.2]*5 + [0.4])

# --- 新增：绘制水印 ---
# 在画布左上角添加署名，使用半透明灰色，低调不抢镜
fig.text(0.02, 0.985, 'X：@xingpt做图', ha='left', va='top', fontsize=14, color='#888888', alpha=0.6, fontweight='medium')

# --- 绘制主标题 ---
fig.text(0.5, 0.96, '2025年美国CPI分项真实趋势解析', ha='center', va='top', fontsize=24, fontweight='heavy', color='#333333')
fig.text(0.5, 0.935, f'数据来源: U.S. Bureau of Labor Statistics | 覆盖 {len(raw_df)} 个关键商品与服务 | 风格: Nano Banana', 
         ha='center', va='top', fontsize=11, color='#757575')

# --- 绘制 TOP 5 区域 ---
# 添加区域标题，使用更活泼的字体和图标
fig.text(0.08, 0.89, '🚀 涨幅前五名 (Top Risers)', fontsize=18, fontweight='bold', color='#BF360C')
for i in range(len(df_top)):
    ax = fig.add_subplot(gs[i+1, 0])
    # 调整每个子图的位置，使其左右留白，更有卡片感
    pos = ax.get_position()
    ax.set_position([pos.x0 + 0.05, pos.y0, pos.width * 0.9, pos.height])
    apply_nano_banana_style(ax, df_top.iloc[i], i, is_top=True)

# --- 绘制 BOTTOM 5 区域 ---
fig.text(0.08, 0.44, '🌊 跌幅前五名 (Top Fallers)', fontsize=18, fontweight='bold', color='#00695C')
for i in range(len(df_bottom)):
    # Bottom 5 占用索引 8-12
    ax = fig.add_subplot(gs[i+8, 0])
    pos = ax.get_position()
    ax.set_position([pos.x0 + 0.05, pos.y0, pos.width * 0.9, pos.height])
    apply_nano_banana_style(ax, df_bottom.iloc[i], i, is_top=False)

# --- 调整布局与保存 ---
# 增加子图间的垂直间距，使卡片更独立
plt.subplots_adjust(hspace=0.5, top=0.9, bottom=0.05)

output_path = 'cpi_nano_banana_watermarked.png'
# 保存时设置较高的 DPI 和边框裁剪
plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor(), pad_inches=0.1)
print(f"✨ 带水印的美化图表已成功生成: {output_path}")

# 显示图片 (如果在终端运行需支持 GUI)
plt.show()