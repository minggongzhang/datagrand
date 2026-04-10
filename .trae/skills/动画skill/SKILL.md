---
name: 动画skill
description: 为页面的图片和文字生成动画效果
---

# 图片视窗动画浮现实现总结

## 实现过程

### 1. 问题分析
用户需要实现当图片进入视窗时从下往上浮现的动画效果，以提升页面的视觉体验。

### 2. 技术选型
- **Intersection Observer API**：用于监测元素是否进入视口
- **Vue 3 组合式 API**：使用 `ref`、`onMounted`、`onBeforeUnmount` 等钩子
- **CSS 过渡动画**：使用 `transition` 属性实现平滑的动画效果

### 3. 实现步骤

#### 步骤1：添加动画类和初始状态
为需要动画的元素添加 `animate-on-scroll` 类，设置初始状态为透明和向下偏移：
```css
.animate-on-scroll {
  opacity: 0;
  transform: translateY(30px);
  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
}
```

#### 步骤2：添加动画触发类
定义 `animate-in` 类，当元素进入视口时添加此类：
```css
.animate-in {
  opacity: 1;
  transform: translateY(0);
}
```

#### 步骤3：实现元素收集
使用 Vue 3 的 `:ref` 回调函数收集所有需要动画的元素：
```javascript
const animateElements = ref([]);

const registerElement = (el) => {
  if (el && !animateElements.value.includes(el)) {
    animateElements.value.push(el);
  }
};
```

#### 步骤4：配置 Intersection Observer
在 `onMounted` 钩子中配置 Intersection Observer：
```javascript
const options = {
  root: null,
  rootMargin: '0px',
  threshold: 0.1
};

observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('animate-in');
      observer.unobserve(entry.target);
    }
  });
}, options);
```

#### 步骤5：观察元素
观察所有收集到的元素：
```javascript
animateElements.value.forEach(element => {
  if (element) {
    observer.observe(element);
  }
});
```

#### 步骤6：清理资源
在 `onBeforeUnmount` 钩子中清理 Intersection Observer：
```javascript
if (observer) {
  observer.disconnect();
}
```

### 4. 代码结构
- **模板部分**：为需要动画的元素添加 `animate-on-scroll` 类和 `:ref="registerElement"`
- **脚本部分**：实现元素收集、Intersection Observer 配置和生命周期钩子
- **样式部分**：定义动画类和过渡效果

### 5. 效果说明
当用户滚动页面时，图片和文本元素会在进入视口时从下往上平滑浮现，提升页面的视觉吸引力和用户体验。

## 生成的 Skill

### 技能名称
视窗滚动动画浮现效果

### 技能描述
实现当元素进入视窗时从下往上浮现的动画效果，提升页面的视觉体验。

### 实现步骤
1. **添加动画类**：为需要动画的元素添加 `animate-on-scroll` 类
2. **定义动画样式**：设置初始状态和动画触发状态
3. **实现元素收集**：使用 `:ref` 回调函数收集元素
4. **配置 Intersection Observer**：监测元素是否进入视口
5. **触发动画**：当元素进入视口时添加动画类
6. **清理资源**：在组件卸载时清理 Intersection Observer

### 代码示例

```vue
<template>
  <div class="page">
    <h1 class="animate-on-scroll" :ref="registerElement">标题</h1>
    <p class="animate-on-scroll" :ref="registerElement">描述文本</p>
    <img 
      src="/path/to/image.jpg" 
      alt="图片" 
      class="animate-on-scroll" 
      :ref="registerElement"
    />
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue';

// 存储需要动画的元素
const animateElements = ref([]);
// 存储Intersection Observer实例
let observer = null;

// 注册元素到动画列表
const registerElement = (el) => {
  if (el && !animateElements.value.includes(el)) {
    animateElements.value.push(el);
  }
};

onMounted(() => {
  // 配置Intersection Observer
  const options = {
    root: null, // 使用视口作为根
    rootMargin: '0px', // 边缘阈值
    threshold: 0.1 // 当元素10%进入视口时触发
  };

  // 创建Intersection Observer实例
  observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        // 当元素进入视口时，添加动画类
        entry.target.classList.add('animate-in');
        // 一旦元素被观察并添加了动画，可以停止观察它
        observer.unobserve(entry.target);
      }
    });
  }, options);

  // 观察所有需要动画的元素
  animateElements.value.forEach(element => {
    if (element) {
      observer.observe(element);
    }
  });
});

onBeforeUnmount(() => {
  // 清理Intersection Observer
  if (observer) {
    observer.disconnect();
  }
});
</script>

<style scoped>
/* 动画效果 */
.animate-on-scroll {
  opacity: 0;
  transform: translateY(30px);
  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
}

.animate-in {
  opacity: 1;
  transform: translateY(0);
}
</style>
```

### 适用场景
- 产品展示页面
- 长页面滚动效果
- 图片画廊
- 内容逐步揭示效果

### 优势
- **性能优化**：只在元素进入视口时触发动画，减少不必要的计算
- **用户体验**：平滑的动画效果提升页面的视觉吸引力
- **易于实现**：使用现代浏览器API，代码简洁清晰
- **兼容性好**：Intersection Observer API在现代浏览器中广泛支持