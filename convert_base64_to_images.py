import re
import base64
import os

# 输入和输出文件路径
input_html_path = 'd:\\zgm_2026_0403\\01_达观\\源码\\products\\Recommend\\recommend.html'
output_html_path = 'd:\\zgm_2026_0403\\01_达观\\src\\views\\products\\Recommend.vue'
output_image_dir = 'd:\\zgm_2026_0403\\01_达观\\public\\images\\products\\recommend'

# 确保输出目录存在
os.makedirs(output_image_dir, exist_ok=True)

# 读取HTML文件内容
with open(input_html_path, 'r', encoding='utf-8') as f:
    html_content = f.read()

# 正则表达式匹配base64图片
# 匹配 <img src="data:image/png;base64,base64_data" ... > 格式的图片
img_pattern = re.compile(r'<img[^>]*src="data:image/(png|jpg|jpeg|gif);base64,([^"]*)"[^>]*>')

# 匹配背景图片中的base64图片
# 匹配 background-image:url(data:image/png;base64,base64_data) 格式的图片
bg_pattern = re.compile(r'background-image:url\(data:image/(png|jpg|jpeg|gif);base64,([^\)]*)\)')

# 图片计数器
img_count = 0

# 处理 <img> 标签中的base64图片
def process_img_tags(match):
    global img_count
    img_count += 1
    img_type = match.group(1)
    base64_data = match.group(2)
    
    # 生成图片文件名
    img_name = f'recommend-{img_count}.{img_type}'
    img_path = os.path.join(output_image_dir, img_name)
    
    # 解码base64数据并保存为图片
    try:
        with open(img_path, 'wb') as f:
            f.write(base64.b64decode(base64_data))
        print(f'Saved image: {img_name}')
    except Exception as e:
        print(f'Error saving image {img_name}: {e}')
        return match.group(0)
    
    # 返回替换后的 <img> 标签，使用相对路径
    relative_path = f'/images/products/recommend/{img_name}'
    return f'<img src="{relative_path}" alt="Recommend image {img_count}" />'

# 处理背景图片中的base64图片
def process_bg_images(match):
    global img_count
    img_count += 1
    img_type = match.group(1)
    base64_data = match.group(2)
    
    # 生成图片文件名
    img_name = f'recommend-bg-{img_count}.{img_type}'
    img_path = os.path.join(output_image_dir, img_name)
    
    # 解码base64数据并保存为图片
    try:
        with open(img_path, 'wb') as f:
            f.write(base64.b64decode(base64_data))
        print(f'Saved background image: {img_name}')
    except Exception as e:
        print(f'Error saving background image {img_name}: {e}')
        return match.group(0)
    
    # 返回替换后的背景图片URL，使用相对路径
    relative_path = f'/images/products/recommend/{img_name}'
    return f'background-image:url({relative_path})'

# 处理HTML内容
processed_content = img_pattern.sub(process_img_tags, html_content)
processed_content = bg_pattern.sub(process_bg_images, processed_content)

# 读取Recommend.vue文件的内容
if os.path.exists(output_html_path):
    with open(output_html_path, 'r', encoding='utf-8') as f:
        vue_content = f.read()
else:
    # 如果文件不存在，创建一个新的
    vue_content = '<template>\n  <div class="product-page"></div>\n</template>\n\n<script setup>\n// 组件逻辑将在这里添加\n</script>\n\n<style scoped>\n/* 组件样式将在这里添加 */\n</style>'

# 提取HTML中的Recommend相关内容
# 这里我们需要找到Recommend相关的部分并替换
# 由于HTML结构可能复杂，我们只提取<body>部分的内容
body_pattern = re.compile(r'<body[^>]*>([\s\S]*)</body>')
body_match = body_pattern.search(processed_content)
if body_match:
    body_content = body_match.group(1)
else:
    body_content = processed_content

# 替换Recommend.vue中的内容
# 我们需要找到产品页面的主要内容部分并替换
# 假设产品页面的内容在 <div class="product-page"> 标签内
product_page_pattern = re.compile(r'<div class="product-page">[\s\S]*</div>')
if product_page_pattern.search(vue_content):
    new_vue_content = product_page_pattern.sub(f'<div class="product-page">{body_content}</div>', vue_content)
else:
    # 如果没有找到 product-page 标签，就替换整个内容
    new_vue_content = f'<template>\n  <div class="product-page">{body_content}</div>\n</template>\n\n<script setup>\n// 组件逻辑将在这里添加\n</script>\n\n<style scoped>\n/* 组件样式将在这里添加 */\n</style>'

# 保存处理后的Recommend.vue文件
with open(output_html_path, 'w', encoding='utf-8') as f:
    f.write(new_vue_content)

print(f'\nProcessed {img_count} images')
print(f'Saved processed HTML to {output_html_path}')
print(f'Saved images to {output_image_dir}')
