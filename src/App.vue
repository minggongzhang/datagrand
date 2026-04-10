<template>
  <div class="app">
    <!-- 导航栏 -->
    <Navbar />

    <router-view v-slot="{ Component }">
      <transition name="fade" mode="out-in">
        <component :is="Component" />
      </transition>
    </router-view>

    <!-- 页脚 -->
    <Footer />

    <!-- 右侧固定容器 -->
    <FixedRightContainer />
  </div>
</template>

<script setup>
import Navbar from "./components/Navbar.vue";
import Footer from "./components/Footer.vue";
import FixedRightContainer from "./components/FixedRightContainer.vue";
</script>

<style scoped>
</style>