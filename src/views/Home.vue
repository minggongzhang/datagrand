<template>
  <el-main class="datagrand-main">
    <!-- 轮播图区域 -->
    <Carousel />

    <!-- 核心产品区域 -->
    <CoreProducts />

    <!-- 解决方案展示区域 -->
    <Solutions />

    <!-- 应用场景 -->
    <ApplicationScenes />

    <!-- 合作伙伴展示 -->
    <Partners />

    <!-- 免费试用 -->
    <FreeTrial />
  </el-main>
</template>

<script setup>
import Carousel from "../components/Carousel.vue";
import CoreProducts from "../components/CoreProducts.vue";
import Solutions from "../components/Solutions.vue";
import ApplicationScenes from "../components/ApplicationScenes.vue";
import Partners from "../components/Partners.vue";
import FreeTrial from "../components/FreeTrial.vue";
</script>

<style scoped>
/* 动画效果 */
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes slideInLeft {
  from {
    opacity: 0;
    transform: translateX(-50px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

@keyframes slideInRight {
  from {
    opacity: 0;
    transform: translateX(50px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

@keyframes hover-scale {
  from {
    transform: scale(1);
  }
  to {
    transform: scale(1.05);
  }
}

/* 为各个组件添加动画效果 */
:deep(.datagrand-carousel) {
  animation: fadeIn 1s ease-out 0.3s both;
}

:deep(.datagrand-core-products) {
  animation: fadeIn 1s ease-out 0.5s both;
}

:deep(.datagrand-solutions) {
  animation: fadeIn 1s ease-out 0.7s both;
}

:deep(.datagrand-application-scenes) {
  animation: fadeIn 1s ease-out 0.9s both;
}

:deep(.datagrand-partners) {
  animation: fadeIn 1s ease-out 1.1s both;
}

:deep(.datagrand-free-trial) {
  animation: fadeIn 1s ease-out 1.3s both;
}
</style>