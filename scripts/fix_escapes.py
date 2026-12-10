#!/usr/bin/env python3
"""fix_escapes.py — correct mis-typed unicode escape sequences in generation scripts.
Each tuple: (file, wrong_escape_substring, correct_escape_substring)."""

FIXES = {
    '/home/z/my-project/scripts/gen_docx_01.js': [
        ('\\u7f16\\u7ea2', '\\u7f16\\u7eb9'),                    # 编纤 -> 编纂
        ('\\u7c56\\u9c7c', '\\u78c1\\u94c1'),                    # 篱鱼 -> 磁铁
        ('\\u4e0d\\u6316\\u5361\\u9879\\u8d28\\u4fdd\\u969c', '\\u4e0d\\u865a\\u6784\\u7eaa\\u5f8b'),  # 不挖卡项质保障 -> 不虚构纪律
        ('\\u4e0d\\u6316\\u5361\\u524d\\u63d0', '\\u4e0d\\u865a\\u6784\\u524d\\u63d0'),  # 不挖卡前提 -> 不虚构前提
        ('\\u7a7a\\u964b', '\\u7a7a\\u7f3a'),                    # 空陋 -> 空缺
        ('\\u767d\\u767d\\u732e', '\\u767d\\u76ae\\u4e66'),      # 白白献 -> 白皮书
        ('\\u6d1b\\u6d1e', '\\u6f0f\\u6d1e'),                    # 洛洞 -> 漏洞
        ('\\u6001\\u6001\\u52bf', '\\u6001\\u52bf'),              # 态态势 -> 态势
        ('\\u8baf\\u522b', '\\u8bc6\\u522b'),                    # 讯别 -> 识别
        ('\\u9ed1\\u5ba2\\u5316\\u9648\\u8bcd\\u56fe\\u7247', '\\u9ed1\\u5ba2\\u4fd7\\u5957\\u56fe\\u7247'),  # 黑客化陈词图片 -> 黑客俗套图片
    ],
    '/home/z/my-project/scripts/gen_docx_02.js': [
        ('\\u4e0d\\u6316\\u5361\\uff08', '\\u4e0d\\u865a\\u6784\\uff08'),  # 不挖卡（ -> 不虚构（
        ('\\u9527\\u70b9', '\\u951a\\u70b9'),                    # 锺点 -> 锚点
        ('\\u4fe1\\u9053', '\\u6e20\\u9053'),                    # 信道 -> 渠道
        ('\\u8bf6\\u4e2a\\u5165\\u53e3', '\\u591a\\u4e2a\\u5165\\u53e3'),  # 诶个入口 -> 多个入口
        ('\\u672a\\u77e5\\u89c9', '\\u672a\\u89c9\\u5bdf'),      # 未知觉 -> 未觉察
        ('\\u5165\\u5f85', '\\u4e0a\\u624b'),                    # 入待 -> 上手
        ('\\u62a4\\u9053', '\\u62e5\\u62a4'),                    # 护道 -> 拥护
        ('\\u7ebf\\u4e0b\\u7ad9\\u70b9\\u5730\\u56fe', '\\u7ad9\\u70b9\\u5730\\u56fe'),  # 线下站点地图 -> 站点地图
        ('\\u96cf\\u5f62\\u753b\\u50cf', '\\u753b\\u50cf\\u96cf\\u5f62'),  # 雏形画像 -> 画像雏形
        ('\\u8d2d\\u4e70\\u5355\\u5143', '\\u51b3\\u7b56\\u5355\\u5143'),  # 购买单元 -> 决策单元
    ],
    '/home/z/my-project/scripts/gen_docx_04.js': [
        ('\\u4fe1\\u53f7\\u7425\\u3001\\u94db\\u84dd\\u77f3\\u58a8\\u7eff', '\\u4fe1\\u53f7\\u7425\\u73c0\\u3001\\u94f1\\u84dd'),  # 信号琥、铛蓝石墨绿 -> 信号琥珀、铱蓝
        ('\\u7a0b\\u6452\\u8981', '\\u6458\\u8981'),              # 程摒要 -> 摘要
        ('\\u6c34\\u6d3b/\\u5916\\u8ddd', '\\u680f\\u8ddd/\\u5916\\u8fb9\\u8ddd'),  # 水活/外距 -> 栏距/外边距
        ('\\u4fc7\\u5e02\\u5e7b\\u70b9', '\\u6076\\u4fd7\\u5957\\u8def'),  # 俇市幻点 -> 恶俗套路
        ('\\u6be8\\u7c73', '\\u6beb\\u79d2'),                    # 毨米 -> 毫秒
        ('\\u7ebf\\u5b62', '\\u63cf\\u8fb9'),                    # 线孢 -> 描边
        ('\\u539f\\u5219\\u4e0a\\u670d\\u4ece\\u65e0\\u76ee\\u7684', '\\u539f\\u5219\\u4e0a\\u6452\\u5f03\\u65e0\\u76ee\\u7684'),  # 原则上服从无目的 -> 原则上摒弃无目的
        ('\\u643a\\u5e26\\u4e0d\\u6316\\u5361\\u653f\\u7b56', '\\u643a\\u5e26\\u4e0d\\u865a\\u6784\\u653f\\u7b56'),  # 携带不挖卡政策 -> 携带不虚构政策
    ],
    '/home/z/my-project/scripts/gen_docx_05.js': [
        ('\\u4e00\\u767e\\u4e5d\\u6761', '119 \\u6761'),          # 一百九条 -> 119 条
        ('\\u82f1\\u8bed\\u4e58\\u4f59\\u8bcd', '\\u82f1\\u8bed\\u5316\\u7528\\u8bcd'),  # 英语乘余词 -> 英语化用词
        ('\\u5173\\u952e\\u8bcd\\u4e53\\u7cfb', '\\u5173\\u952e\\u8bcd\\u4f53\\u7cfb'),  # 关键词乓系 -> 关键词体系
        ('\\u53bb\\u97f3\\u7b26', '\\u53bb\\u53d8\\u97f3\\u7b26'),  # 去音符 -> 去变音符
    ],
}

for path, fixes in FIXES.items():
    src = open(path, encoding='utf-8').read()
    print(f"== {path}")
    for wrong, right in fixes:
        n = src.count(wrong)
        if n:
            src = src.replace(wrong, right)
            print(f"   {wrong!r} -> {right!r}  x{n}")
        else:
            print(f"   WARN not found: {wrong!r}")
    open(path, 'w', encoding='utf-8').write(src)
print("DONE")
