# 数据转换部分
data = [{'source': '天鲨Skyshark子母炸弹', 'target': '意大利', 'type': '产国'}, {'source': '意大利飞机公司', 'target': '意大利', 'type': '属于'}, {'source': '意大利飞机公司', 'target': '天鲨Skyshark子母炸弹', 'type': '生产研发'}, {'source': '威尔哥Virgo减速炸弹', 'target': '瑞典', 'type': '产国'}, {'source': 'FFV军械公司', 'target': '瑞典', 'type': '属于'}, {'source': 'FFV军械公司', 'target': '威尔哥Virgo减速炸弹', 'type': '生产研发'}, {'source': '卡多恩MK81828384 低阻爆破炸弹', 'target': '智利', 'type': '产国'}, {'source': '智利卡多恩工业公司', 'target': '智利', 'type': '属于'}, {'source': '智利卡多恩工业公司', 'target': '卡多恩MK81828384 低阻爆破炸弹', 'type': '生产研发'}, {'source': '25050015003000kg3型低阻爆破炸弹', 'target': '中国', 'type': '产国'}, {'source': '中国北方工业（集团）总公司', 'target': '25050015003000kg3型低阻爆破炸弹', 'type': '生产研发'}, {'source': '斯布CB子母炸弹', 'target': '智利', 'type': '产国'}, {'source': '智利卡多恩工业公司', 'target': '斯布CB子母炸弹', 'type': '生产研发'}, {'source': '怪兽GRIFFIN激光制导炸弹', 'target': '以 色列', 'type': '产国'}, {'source': '以色列飞机工业公司', 'target': '怪兽GRIFFIN激光制导炸弹', 'type': '生产研发'}, {'source': '阿塔普ATAP-1000 子母炸弹', 'target': '以色列', 'type': '产国'}, {'source': '以色列军事工业公司', 'target': '阿塔普ATAP-1000 子母炸弹', 'type': '生产研发'}, {'source': '法马伊MK81828384 低阻爆破炸弹', 'target': '智利', 'type': '产国'}, {'source': '智利法马伊(FAMAE)公司', 'target': '智利', 'type': '属于'}, {'source': '智利法马伊(FAMAE)公司', 'target': '法马伊MK81828384 低阻爆破炸弹', 'type': '生产研发'}, {'source': '威布WB子母炸弹', 'target': '智利', 'type': '产国'}, {'source': '智利费里马尔公司', 'target': '智利', 'type': '属于'}, {'source': '智利费里马尔公司', 'target': '威布WB子母炸弹', 'type': '生产研发'}, {'source': '塔尔12TAL12子母炸弹', 'target': '以色列', 'type': '产国'}, {'source': '以色列拉斐尔公司', 'target': '塔尔12TAL12子母炸弹', 'type': '生产研发'}, {'source': 'Mk 14型鱼雷', 'target': '美国', 'type': '产国'}, {'source': '军械局', 'target': '美国', 'type': '属于'}, {'source': '军械局', 'target': 'Mk 14型鱼雷', 'type': '生产研发'}, {'source': '鱼-6型鱼雷', 'target': '中国', 'type': '产国'}, {'source': '舰船研究院705所', 'target': '中国', 'type': '属于'}, {'source': '舰船研究院705所', 'target': '鱼-6型鱼雷', 'type': '生产研发'}, {'source': '鱼-1型鱼雷', 'target': '中国', 'type': '产国'}, {'source': '舰船研究院705所', 'target': '鱼-1型鱼雷', 'type': '生产研发'}, {'source': 'F17线导鱼 雷', 'target': '法国', 'type': '产国'}, {'source': '法国海军装备技术局', 'target': '法国', 'type': '属于'}, {'source': '法国海军装备技术局', 'target': 'F17线导鱼雷', 'type': '生产 研发'}, {'source': '鱼-4型鱼雷', 'target': '中国', 'type': '产国'}, {'source': '西北工程大学和东风制造厂（研发），平阳机械厂（制造）', 'target': '中国', 'type': '属于'}, {'source': '西北工程大学和东风制造厂（研发），平阳机械厂（制造）', 'target': '鱼-4型鱼雷', 'type': '生产研发'}, {'source': '53-65KE反舰鱼雷', 'target': '中国', 'type': '产国'}, {'source': ' 鱼-5型鱼雷', 'target': '中国', 'type': '产国'}, {'source': 'SUT线导鱼雷', 'target': '德国', 'type': '产国'}, {'source': '德国STN阿特拉斯电子公司', 'target': '德国', 'type': '属于'}, {'source': '德国STN阿特拉斯电子公司', 'target': 'SUT线导鱼雷', 'type': '生产研发'}, {'source': '鱼-3型鱼雷', 'target': '中国', 'type': '产国'}, {'source': '舰船研究院705所', 'target': '鱼-3型鱼雷', 'type': '生产研发'}, {'source': 'TP45线导鱼雷', 'target': '瑞典', 'type': '产国'}, {'source': '瑞典博福斯公司', 'target': 'TP45线导鱼雷', 'type': '生产研发'}, {'source': '鱼-2型鱼雷', 'target': '中国', 'type': '产国'}, {'source': '374厂，705所', 'target': '中国', 'type': '属于'}, {'source': '374厂，705所', 'target': '鱼-2型鱼雷', 'type': '生产研发'}, {'source': '鱼-7反潜鱼雷美版MK46', 'target': '中国', 'type': '产国'}, {'source': '西安精密机械研究所，西北工业大学', 'target': '中国', 'type': '属于'}, {'source': '西 安精密机械研究所，西北工业大学', 'target': '鱼-7反潜鱼雷美版MK46', 'type': '生产研发'}, {'source': 'DM2A3线导鱼雷', 'target': '德国', 'type': '产国'}, {'source': '德国STN阿特拉斯电子公司和意大利塞莱尼亚公司', 'target': '德国', 'type': '属于'}, {'source': '德国STN阿特拉斯电子公司和意大利塞莱尼亚公司', 'target': 'DM2A3线导鱼雷', 'type': '生产研发'}, {'source': 'Mk37-1线导鱼雷', 'target': '美国', 'type': '产国'}, {'source': 'NT37F-2线导鱼雷', 'target': '美国', 'type': '产国'}, {'source': '美国联合技术系统公司', 'target': '美国', 'type': '属于'}, {'source': '美国联合技术系统公司', 'target': 'NT37F-2线导鱼雷', 'type': '生产研发'}, {'source': 'TEST-71反潜鱼雷', 'target': '苏/俄', 'type': '产国'}, {'source': 'TP617线 导鱼雷', 'target': '瑞典', 'type': '产国'}, {'source': '瑞典博福斯公司', 'target': 'TP617线导鱼雷', 'type': '生产研发'}, {'source': '矛鱼线导鱼雷', 'target': '英国', 'type': '产国'}, {'source': '英国马可尼水下系统有限公司', 'target': '英国', 'type': '属于'}, {'source': '英国马可尼水下系统有限公司', 'target': '矛鱼线导鱼雷', 'type': '生产研发'}, {'source': '53-65KE反舰鱼雷', 'target': '苏/俄', 'type': '产国'}, {'source': 'A184线导鱼雷', 'target': '意大利', 'type': '产国'}, {'source': '意大利白头公司', 'target': '意大利', 'type': '属于'}, {'source': '意大利白头公司', 'target': 'A184线导鱼雷', 'type': '生产研发'}, {'source': '89式线导鱼雷', 'target': '日本', 'type': '产国'}, {'source': '日本三菱重工业公司', 'target': '89式线导鱼雷', 'type': '生产研发'}, {'source': '米拉斯舰潜导弹', 'target': '法国', 'type': '产国'}, {'source': '意大利奥托梅莱拉公司，法国马特拉公司', 'target': '法国', 'type': '属于'}, {'source': '意大利奥托梅莱拉公司，法国马特拉公司', 'target': '米拉斯舰潜导弹', 'type': '生产研发'}, {'source': 'ET-52鱼雷', 'target': '中国', 'type': '产国'}, {'source': '西安精密机械研究所', 'target': '中国', 'type': '属于'}, {'source': '西安精密机械研究所', 'target': 'ET-52鱼雷', 'type': '生产研发'}, {'source': '玛拉丰舰潜导弹', 'target': '法 国', 'type': '产国'}, {'source': '法国航空工业公司', 'target': '法国', 'type': '属于'}, {'source': '法国航空工业公司', 'target': '玛拉丰舰潜导弹', 'type': '生产研发'}, {'source': 'Mk24线导鱼雷', 'target': '英国', 'type': '产国'}, {'source': '英国马可尼水下系统有限公司', 'target': 'Mk24线导鱼雷', 'type': '生产研发'}, {'source': ' MK46反潜鱼雷', 'target': '美 国', 'type': '产国'}, {'source': '航空喷气电子系统公司，霍尼韦尔防务系统公司', 'target': '美国', 'type': '属于'}, {'source': '航空喷气电子系统公司，霍尼韦尔防务系统公司', 'target': ' MK46反潜鱼雷', 'type': '生产研发'}, {'source': 'Mk-46鱼雷', 'target': '美国', 'type': '产国'}, {'source': '霍尼韦尔公司', 'target': '美国', 'type': '属于'}, {'source': '霍尼韦尔公司', 'target': 'Mk-46鱼雷', 'type': '生产研发'}, {'source': 'MK7121321242532航空鱼雷', 'target': '美国', 'type': '产国'}, {'source': '海军水中武器站，通用电气公司，西屋电气公司', 'target': '美国', 'type': '属于'}, {'source': '海军水中武器站，通用电气公司，西屋电气公司', 'target': 'MK7121321242532航空鱼雷', 'type': '生产研发'}, {'source': 'Mk48线导鱼雷', 'target': '美国', 'type': '产国'}, {'source': 'MK4243反潜鱼雷', 'target': '美国', 'type': '产国'}, {'source': '通用电气公司', 'target': 'MK4243反潜鱼雷', 'type': '生产研发'}, {'source': 'MK50反潜鱼雷', 'target': '美国', 'type': '产国'}, {'source': '霍尼韦尔防务系统公司，加雷特公司', 'target': '美国', 'type': '属于'}, {'source': '霍尼韦尔防务系统公司，加雷特公 司', 'target': 'MK50反潜鱼雷', 'type': '生产研发'}, {'source': ' MK3441航空反潜鱼雷', 'target': '美国', 'type': '产国'}, {'source': '美国机械铸造公司，通用公司', 'target': '美国', 'type': '属于'}, {'source': '美国机械铸造公司，通用公司', 'target': ' MK3441航空反潜鱼雷', 'type': '生产研发'}, {'source': 'SST-4线导鱼雷', 'target': '德国', 'type': '产国'}, {'source': '联邦德国STN阿特拉斯电子公司', 'target': '德国', 'type': '属于'}, {'source': '联邦德国STN阿特拉斯电子公司', 'target': 'SST-4线导鱼雷', 'type': '生产研发'}, {'source': '哈特托普操练鱼雷', 'target': '美国', 'type': '产国'}, {'source': '霍尼韦尔防务系统公司', 'target': '美国', 'type': '属于'}, {'source': '霍尼韦尔防务系统公司', 'target': '哈特托普操练鱼雷', 'type': '生产研发'}, {'source': 'A290线导鱼雷', 'target': '意大利', 'type': '产国'}, {'source': '意大利白头公司', 'target': 'A290线导鱼雷', 'type': '生产研发'}, {'source': '伊卡拉M1舰潜导弹', 'target': '澳大利亚', 'type': '产国'}, {'source': '澳大利亚航空航天技术公司', 'target': '澳大利亚', 'type': '属于'}, {'source': '澳大利亚航空航天技术公司', 'target': '伊卡拉M1舰潜导弹', 'type': '生产研发'}, {'source': 'NTL90自导鱼雷', 'target': '法国', 'type': '产国'}, {'source': '法国海军技术装备局', 'target': '法国', 'type': '属于'}, {'source': '法国海军技术装备局', 'target': 'NTL90自导鱼雷', 'type': '生产研发'}, {'source': 'TP43反潜鱼雷', 'target': '瑞典', 'type': '产国'}, {'source': '法伦多纳公司', 'target': '瑞典', 'type': '属于'}, {'source': '法伦多纳公司', 'target': 'TP43反潜鱼雷', 'type': '生产研发'}, {'source': '虹鱼反潜鱼雷', 'target': '英国', 'type': '产国'}, {'source': '马可尼空间防务公司水下武器系统部', 'target': '英国', 'type': '属于'}, {'source': '马可尼空间防务公司水下武器系统部', 'target': '虹鱼反潜鱼雷', 'type': '生产研发'}, {'source': 'L-4反潜鱼雷', 'target': '法国', 'type': '产国'}, {'source': '法国国防部舰艇制造局，法国国防部舰艇武器制造局', 'target': '法国', 'type': '属于'}, {'source': '法国国防部舰艇制造局，法国国防部舰艇武器 制造局', 'target': 'L-4反潜鱼雷', 'type': '生产研发'}, {'source': 'G-RX-4航空反潜鱼雷', 'target': '日本', 'type': '产国'}, {'source': '三菱重工业公司', 'target': 'G-RX-4航空反潜鱼 雷', 'type': '生产研发'}, {'source': 'A-244A-290反潜鱼雷', 'target': '意大利', 'type': '产国'}, {'source': '白头公司', 'target': '意大利', 'type': '属于'}, {'source': '白头公司', 'target': 'A-244A-290反潜鱼雷', 'type': '生产研发'}, {'source': 'TP45反潜鱼雷', 'target': '瑞典', 'type': '产国'}, {'source': '法伦多纳公司', 'target': 'TP45反潜鱼雷', 'type': '生产研发'}, {'source': '阿波尔-2Э航空反潜鱼雷', 'target': '苏/俄', 'type': '产国'}, {'source': '全俄防务出口公司', 'target': '阿波尔-2Э航空反潜鱼雷', 'type': '生产研发'}, {'source': 'MU-90反潜鱼雷', 'target': '法国', 'type': '产国'}, {'source': '欧洲鱼雷GIE公司', 'target': '法国', 'type': '属于'}, {'source': '欧洲鱼雷GIE公司', 'target': 'MU-90反潜鱼雷', 'type': '生产研发'}, {'source': '海鳝反潜鱼雷', 'target': '法国', 'type': '产国'}, {'source': '法国国防部舰艇制造局', 'target': '法国', 'type': '属于'}, {'source': '法国国防部舰艇制造局', 'target': '海鳝反潜鱼雷', 'type': '生产研发'}, {'source': 'TP42反潜鱼雷', 'target': '瑞典', 'type': '产国'}, {'source': '法伦多纳公司', 'target': 'TP42反潜鱼雷', 'type': '生产研发'}, {'source': 'Э45Э53АПСЭТ-95反潜鱼雷', 'target': '苏/俄', 'type': '产国'}, {'source': 'Э45/Э53/АПСЭТ-95', 'target': '苏/俄', 'type': '属于'}, {'source': 'Э45/Э53/АПСЭТ-95', 'target': 'Э45Э53АПСЭТ-95反潜鱼雷', 'type': '生产研发'}, {'source': 'A3自导鱼雷', 'target': '苏/俄', 'type': '产国'}, {'source': '魟鱼自导鱼雷', 'target': '英国', 'type': '产国'}, {'source': '英国马可尼公司', 'target': '英国', 'type': '属于'}, {'source': '英国马可尼公司', 'target': '魟鱼自导鱼雷', 'type': '生产研发'}, {'source': '65型自导鱼雷', 'target': '苏/俄', 'type': '产国'}, {'source': '苏联基德罗普里博中央科学研究所', 'target': '苏/俄', 'type': '属于'}, {'source': '苏联基德罗普里博中央科学研究所', 'target': '65型自导鱼雷', 'type': '生产研发'}, {'source': 'Mk50自导鱼雷', 'target': '美国', 'type': '产国'}, {'source': '美国霍尼韦尔公司', 'target': 'Mk50自导鱼雷', 'type': '生产研发'}, {'source': 'A244S自导鱼雷', 'target': '意大利', 'type': '产国'}, {'source': '意大利白头公司', 'target': 'A244S自导鱼雷', 'type': '生产研发'}, {'source': '回天鱼雷', 'target': '日本', 'type': '产国'}, {'source': '山口县大津岛基地', 'target': '日本', 'type': '属于'}, {'source': '山口县大津岛基地', 'target': '回天鱼雷', 'type': '生产研发'}, {'source': 'Mk44自导鱼雷', 'target': '美国', 'type': '产国'}, {'source': '美国联合技术系统公司', 'target': 'Mk44自导鱼雷', 'type': '生产研发'}, {'source': 'Mk46自导鱼雷', 'target': '美国', 'type': '产国'}, {'source': '美国霍尼韦尔公司', 'target': 'Mk46自导鱼雷', 'type': '生产研发'}, {'source': '说客Persuader70mm 航空火箭弹', 'target': '美国', 'type': '产国'}, {'source': 'SCI系统公司', 'target': '美国', 'type': '属于'}, {'source': 'SCI系统公司', 'target': '说客Persuader70mm 航空火箭弹', 'type': '生产研发'}, {'source': '诅尼Zuni航空火箭弹', 'target': '美国', 'type': '产国'}, {'source': '美国海军军械试验站', 'target': '美国', 'type': '属于'}, {'source': '美国海军军械试验站', 'target': '诅尼Zuni航空火箭弹', 'type': '生产研发'}, {'source': '赫夫尔HVR航空火箭弹', 'target': '美国', 'type': '产国'}, {'source': 'BEI防务系统公司，洛克希德导弹空间公司，美国陆军', 'target': '美国', 'type': '属于'}, {'source': 'BEI防务系统公司，洛克希德导弹空间公司 ，美国陆军', 'target': '赫夫尔HVR航空火箭弹', 'type': '生产研发'}, {'source': '妖怪GenieAIR-2AB航空火箭弹', 'target': '美国', 'type': '产国'}, {'source': '美国空军（USAF）', 'target': '美国', 'type': '属于'}, {'source': '美国空军（USAF）', 'target': '妖怪GenieAIR-2AB航空火箭弹', 'type': '生产研发'}, {'source': '海蛇怪Hydra70航空火箭弹', 'target': '美国', 'type': '产国'}, {'source': 'BEI防务系统公司', 'target': '美国', 'type': '属于'}, {'source': 'BEI防务系统公司', 'target': '海蛇怪Hydra70航空火箭弹', 'type': '生产研发'}, {'source': 'C-8KOKOM 航空火箭弹', 'target': '苏/俄', 'type': '产国'}, {'source': '全俄防务出口总公司（VOGED)', 'target': 'C-8KOKOM 航空火箭弹', 'type': '生产研发'}, {'source': 'C-24Б  航空火箭 弹', 'target': '苏/俄', 'type': '产国'}, {'source': '全俄防务出口总公司（VOGED)', 'target': 'C-24Б  航空火箭弹', 'type': '生产研发'}, {'source': '富兹FZ70 航空火箭弹', 'target': ' 比利时', 'type': '产国'}, {'source': '泽布勒赫冶金公司', 'target': '比利时', 'type': '属于'}, {'source': '泽布勒赫冶金公司', 'target': '富兹FZ70 航空火箭弹', 'type': '生产研发'}, {'source': '克尔夫CRV7 航空火箭弹', 'target': '加拿大', 'type': '产国'}, {'source': '瓦尔卡提尔（Valcartier）国防研究院与布里斯托尔宇航公司共同研制', 'target': '加拿大', 'type': '属于'}, {'source': '瓦尔卡提尔（Valcartier）国防研究院与布里斯托尔宇航公司共同研制', 'target': '克尔夫CRV7 航空火箭弹', 'type': '生产研发'}, {'source': '中国China5790130mm系列航空火 箭弹', 'target': '中国', 'type': '产国'}, {'source': '中国北方工业集团总公司', 'target': '中国', 'type': '属于'}, {'source': '中国北方工业集团总公司', 'target': '中国China5790130mm系列航空火箭弹', 'type': '生产研发'}, {'source': 'C-5APC-57航空火箭弹', 'target': '苏/俄', 'type': '产国'}, {'source': '全俄防务出口总公司（VOGED）', 'target': '苏/俄', 'type': '属于'}, {'source': '全俄防务出口总公司（VOGED）', 'target': 'C-5APC-57航空火箭弹', 'type': '生产研发'}, {'source': 'C-13T 航空火箭弹', 'target': '苏/俄', 'type': '产国'}, {'source': '全俄防务出口总公司（VOGED)', 'target': 'C-13T 航空火箭弹', 'type': '生产研发'}, {'source': '斯纳布SNEB68 航空火箭弹', 'target': '法国', 'type': '产国'}, {'source': '法国汤姆逊-布 朗特军械公司(TBA)', 'target': '法国', 'type': '属于'}, {'source': '法国汤姆逊-布朗特军械公司(TBA)', 'target': '斯纳布SNEB68 航空火箭弹', 'type': '生产研发'}, {'source': '博福斯Bofors135航空火箭弹', 'target': '瑞典', 'type': '产国'}, {'source': '阿斯派德-1057航空火箭弹', 'target': '阿根廷', 'type': '产国'}, {'source': '米利塔飞机制造公司', 'target': '阿根廷', 'type': '属于'}, {'source': '米利塔飞机制造公司', 'target': '阿斯派德-1057航空火箭弹', 'type': '生产研发'}, {'source': '斯纳布SNEB37 航空火箭弹', 'target': '法国', 'type': '产国'}, {'source': '法国汤姆逊-布朗特军械公司（TBA)', 'target': '法国', 'type': '属于'}, {'source': '法国汤姆逊-布朗特军械公司（TBA)', 'target': '斯纳布SNEB37 航空火箭弹', 'type': '生产 研发'}, {'source': '多标枪Multi-Dart68100航空火箭弹', 'target': '法国', 'type': '产国'}, {'source': '法国汤姆逊-布朗特军械公司（TBA）', 'target': '法国', 'type': '属于'}, {'source': '法国汤姆逊-布朗特军械公司（TBA）', 'target': '多标枪Multi-Dart68100航空火箭弹', 'type': '生产研发'}, {'source': 'C-25ОФМ 航空火箭弹', 'target': '苏/俄', 'type': '产国'}, {'source': '全俄防务出口总公司（VOGED)', 'target': 'C-25ОФМ 航空火箭弹', 'type': '生产研发'}, {'source': '斯纳布SNEB100 航空火箭弹', 'target': '法国', 'type': '产国'}, {'source': '法国汤 姆逊-布朗特军械公司(TBA)', 'target': '斯纳布SNEB100 航空火箭弹', 'type': '生产研发'}, {'source': 'AN5152型核弹', 'target': '法国', 'type': '产国'}, {'source': '蓝色多瑙河核炸弹', 'target': '英国', 'type': '产国'}, {'source': '英国皇家飞机署', 'target': '英国', 'type': '属于'}, {'source': '英国皇家飞机署', 'target': '蓝色多瑙河核炸弹', 'type': '生产研发'}, {'source': 'Mk 4原子弹', 'target': '美国', 'type': '产国'}, {'source': '洛斯阿拉莫斯实验室', 'target': '美国', 'type': '属于'}, {'source': '洛斯阿拉莫斯实验室', 'target': 'Mk 4原子弹', 'type': '生产研发'}, {'source': 'AN1122型核炸弹', 'target': '法国', 'type': '产国'}, {'source': 'PДC-6C型核炸弹', 'target': '苏/俄', 'type': '产国'}, {'source': 'Mk811钻地核炸弹', 'target': '美国', 'type': '产国'}, {'source': 'Mk57战术核炸弹', 'target': '美国', 'type': '产国'}, {'source': '洛斯阿拉莫斯国家研究所', 'target': '美国', 'type': '属于'}, {'source': '洛斯阿拉莫斯国家研究所', 'target': 'Mk57战术核炸弹', 'type': '生产研发'}, {'source': 'Mk系列核炮弹', 'target': '美国', 'type': '产国'}, {'source': 'Mk5核炸弹', 'target': ' 美国', 'type': '产国'}, {'source': 'PДC-123型原子弹', 'target': '苏/俄', 'type': '产国'}, {'source': 'Mk12核炸弹', 'target': '美国', 'type': '产国'}, {'source': 'MR41型潜地导弹核弹头', 'target': '法国', 'type': '产国'}, {'source': 'W25核战斗部', 'target': '美国', 'type': '产国'}, {'source': '洛斯阿拉莫斯国家研究所', 'target': 'W25核战斗部', 'type': '生产研 发'}, {'source': 'W34多用途核战斗部', 'target': '美国', 'type': '产国'}, {'source': '洛斯阿拉莫斯国家研究所', 'target': 'W34多用途核战斗部', 'type': '生产研发'}, {'source': '小男 孩核炸弹', 'target': '美国', 'type': '产国'}, {'source': '胖子核炸弹', 'target': '美国', 'type': '产国'}, {'source': 'W48核炮弹', 'target': '美国', 'type': '产国'}, {'source': '洛 斯阿拉莫斯国家研究所', 'target': 'W48核炮弹', 'type': '生产研发'}, {'source': 'W44鱼雷核战斗部', 'target': '美国', 'type': '产国'}, {'source': '洛斯阿拉莫斯国家研究所', 'target': 'W44鱼雷核战斗部', 'type': '生产研发'}, {'source': 'W30多用途核战斗部', 'target': '美国', 'type': '产国'}, {'source': '洛斯阿拉莫斯国家研究所', 'target': 'W30多用途核战斗部', 'type': '生产研发'}, {'source': '红须核炸弹', 'target': '英国', 'type': '产国'}, {'source': '英国原子武器研究院', 'target': '英国', 'type': '属于'}, {'source': '英国原子武器研究院', 'target': '红须核炸弹', 'type': '生产研发'}, {'source': '俄罗斯洲际弹道导弹热核弹头', 'target': '苏/俄', 'type': '产国'}, {'source': 'TN7071潜地导弹热核弹头', 'target': '法国', 'type': '产国'}, {'source': '法国原子能委员会', 'target': '法国', 'type': '属于'}, {'source': '法国原子能委员会', 'target': 'TN7071潜地导弹热核弹头', 'type': '生产研发'}, {'source': 'TN90地地导弹热核战斗部', 'target': '法国', 'type': '产国'}, {'source': '法国原子能委员会', 'target': 'TN90地地导弹热核战斗部', 'type': '生产研发'}, {'source': '俄罗斯空射巡航导弹热 核战斗部', 'target': '苏/俄', 'type': '产国'}, {'source': 'WE177热核炸弹', 'target': '英国', 'type': '产国'}, {'source': '俄罗斯潜地弹道导弹热核弹头', 'target': '苏/俄', 'type': ' 产国'}, {'source': 'TN8081空地导弹热核战斗部', 'target': '法国', 'type': '产国'}, {'source': '法国原子能委员会', 'target': 'TN8081空地导弹热核战斗部', 'type': '生产研发'}, {'source核战斗部', 'target': '苏/俄', 'type': '产国'}, {'source': 'WE177热核炸弹', 'target': '英国', 'type': '产国'}, {'source': '俄罗斯潜地弹道导弹热核弹头', 'target': '苏/俄', 'type': ' 核战斗部', 'target': '苏/俄', 'type': '产国'}, {'source': 'WE177热核炸弹', 'target': '英国', 'type': '产国'}, {'source': '俄罗斯潜地弹道导弹热核弹头', 'target': '苏/俄', 'type': ' 核战斗部', 'target': '苏/俄', 'type': '产国'}, {'source': 'WE177热核炸弹', 'target': '英国', 'type': '产国'}, {'source': '俄罗斯潜地弹道导弹热核弹头', 'target': '苏/俄', 'type': ' 产国'}, {'source': 'TN8081空地导弹热核战斗部', 'target': '法国', 'type': '产国'}, {'source': '法国原子能委员会', 'target': 'TN8081空地导弹热核战斗部', 'type': '生产研发'}, {'source': 'TN7576潜地导弹热核弹头', 'target': '法国', 'type': '产国'}, {'source': '法国原子能委员会', 'target': 'TN7576潜地导弹热核弹头', 'type': '生产研发'}, {'source': 'TN6061潜地导弹热核弹头', 'target': '法国', 'type': '产国'}, {'source': '三叉戟潜地导弹热核弹头', 'target': '英国', 'type': '产国'}, {'source': '美国潜地弹道导弹热核弹头', 'target': '美国', 'type': '产国'}, {'source': '俄罗斯海射巡航导弹热核战斗部', 'target': '苏/俄', 'type': '产国'}, {'source': '美国巡航导弹热核战斗部', 'target': '美国', 'type': '产国'}, {'source': '黄太阳 热核炸弹', 'target': '英国', 'type': '产国'}, {'source': '美国洲际弹道导弹热核弹头', 'target': '美国', 'type': '产国'}, {'source': '北极星潜地导弹热核弹头', 'target': '英国', 'type': '产国'}, {'source': '美国MkB系列热核炸弹', 'target': '美国', 'type': '产国'}, {'source': '蓝剑空地导弹热核战斗部', 'target': '英国', 'type': '产国'}, {'source': '核电磁脉冲弹', 'target': '美国', 'type': '产国'}, {'source': '增强X射线弹', 'target': '美国', 'type': '产国'}, {'source': '劳伦斯利弗莫尔研究所', 'target': '美国', 'type': '属于'}, {'source': ' 劳伦斯利弗莫尔研究所', 'target': '增强X射线弹', 'type': '生产研发'}, {'source': 'XM-753中子炮弹', 'target': '美国', 'type': '产国'}, {'source': '劳伦斯利弗莫尔研究所', 'target': 'XM-753中子炮弹', 'type': '生产研发'}, {'source': '核爆激励X射线激光器', 'target': '美国', 'type': '产国'}, {'source': '冲击波弹', 'target': '美国', 'type': '产国'}, {'source': 'W70-3中子战斗部', 'target': '美国', 'type': '产国'}]}]  # 这里替换成你的原始数据

nodes = []
links = []
node_ids = {}

for item in data:
    try:
        source = item['source']
        target = item['target']
        link_type = item['type']
    except KeyError as e:
        print(f"发现格式错误的数据项: {item}")
        continue

    # 处理source节点
    if source not in node_ids:
        nodes.append({'id': len(nodes), 'name': source})
        node_ids[source] = len(nodes) - 1
    # 处理target节点
    if target not in node_ids:
        nodes.append({'id': len(nodes), 'name': target})
        node_ids[target] = len(nodes) - 1
    # 添加链接
    links.append({
        'source': node_ids[source],
        'target': node_ids[target],
        'type': link_type
    })

graph_data = {'nodes': nodes, 'links': links}

# 生成HTML文件
html_template = '''
<!DOCTYPE html>
<html>
<head>
    <title>武器关系图谱</title>
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        .links line {
            stroke: #999;
            stroke-opacity: 0.6;
        }
        .nodes circle {
            stroke: #fff;
            stroke-width: 1.5px;
        }
        .node-text {
            font-size: 10px;
            pointer-events: none;
        }
    </style>
</head>
<body>
    <svg width="1200" height="800"></svg>
    <script>
        const graphData = %s;

        const svg = d3.select("svg");
        const width = +svg.attr("width");
        const height = +svg.attr("height");

        const simulation = d3.forceSimulation(graphData.nodes)
            .force("link", d3.forceLink(graphData.links).id(d => d.id).distance(100))
            .force("charge", d3.forceManyBody().strength(-1000))
            .force("center", d3.forceCenter(width / 2, height / 2))
            .force("collide", d3.forceCollide(20));

        // 绘制连线
        const link = svg.append("g")
            .selectAll("line")
            .data(graphData.links)
            .enter().append("line")
            .attr("stroke-width", 1);

        // 绘制节点
        const node = svg.append("g")
            .selectAll("circle")
            .data(graphData.nodes)
            .enter().append("circle")
            .attr("r", 8)
            .attr("fill", d => {
                if(d.name.includes("公司") || d.name.includes("研究所")) return "#2ca02c";
                if(d.name.endsWith("国")) return "#d62728";
                return "#1f77b4";
            })
            .call(d3.drag()
                .on("start", dragstarted)
                .on("drag", dragged)
                .on("end", dragended));

        // 添加节点文字
        const text = svg.append("g")
            .selectAll("text")
            .data(graphData.nodes)
            .enter().append("text")
            .text(d => d.name)
            .attr("font-size", 10)
            .attr("dx", 10)
            .attr("dy", 4);

        simulation.on("tick", () => {
            link
                .attr("x1", d => d.source.x)
                .attr("y1", d => d.source.y)
                .attr("x2", d => d.target.x)
                .attr("y2", d => d.target.y);
            
            node
                .attr("cx", d => d.x)
                .attr("cy", d => d.y);
            
            text
                .attr("x", d => d.x)
                .attr("y", d => d.y);
        });

        function dragstarted(event, d) {
            if (!event.active) simulation.alphaTarget(0.3).restart();
            d.fx = d.x;
            d.fy = d.y;
        }

        function dragged(event, d) {
            d.fx = event.x;
            d.fy = event.y;
        }

        function dragended(event, d) {
            if (!event.active) simulation.alphaTarget(0);
            d.fx = null;
            d.fy = null;
        }
    </script>
</body>
</html>
'''

import json
with open("weapon_graph.html", "w", encoding="utf-8") as f:
    f.write(html_template %% json.dumps(graph_data, ensure_ascii=False, indent=2))