<template>
  <div class="datagrand-fixed-right-container">
    <!-- 二维码 -->
    <div class="datagrand-fixed-item datagrand-qrcode-item">
      <div class="datagrand-fixed-icon">
        <img src="/images/QRCode1.png" alt="二维码" />
      </div>
      <div class="datagrand-fixed-popup datagrand-qrcode-popup">
        <img src="/images/QRCode2.png" alt="扫码免费试用" />
        <p>扫码免费试用</p>
      </div>
    </div>

    <!-- 联系我们 -->
    <div class="fixed-item contact-item">
      <div class="fixed-icon contact-icon">
        <span>联系我们</span>
      </div>
      <div class="fixed-popup contact-popup">
        <div class="contact-info-popup">
          <div class="contact-item-popup">
            <img src="/images/phone-icon.png" alt="电话" />
            <div>
              <h4>联系热线</h4>
              <p>400-175-9889</p>
            </div>
          </div>
          <div class="contact-item-popup">
            <img src="/images/edit-v2.6a53b36.png" alt="留言" />
            <div>
              <h4>需求留言</h4>
              <p>为了更好理解您的需求，请描述您需要解决的企业问题：</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 返回顶部 -->
    <div
      class="datagrand-fixed-item datagrand-backtop-item"
      :style="{ display: showBackTop ? 'block' : 'none' }"
    >
      <div class="datagrand-fixed-icon" @click="scrollToTop">
        <img src="/images/backTop.png" alt="返回顶部" />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue';

// 控制返回顶部按钮显示/隐藏
const showBackTop = ref(false);

const scrollToTop = () => {
  window.scrollTo({
    top: 0,
    behavior: "smooth",
  });
};

const handleScroll = () => {
  // 兼容不同浏览器的滚动距离获取方法
  const scrollTop =
    window.pageYOffset ||
    document.documentElement.scrollTop ||
    document.body.scrollTop ||
    0;
  showBackTop.value = scrollTop > 200;
  // 打印滚动信息到控制台
  console.log("滚动距离:", scrollTop, "showBackTop:", showBackTop.value);
};

// 生命周期钩子
onMounted(() => {
  // 初始加载时调用一次，确保状态正确
  handleScroll();
  // 添加滚动事件监听器
  console.log("添加滚动事件监听器");
  window.addEventListener("scroll", handleScroll);
  // 也尝试在document上添加滚动事件监听器，确保能够捕获到滚动事件
  document.addEventListener("scroll", handleScroll);
});

onBeforeUnmount(() => {
  // 移除滚动事件监听器
  window.removeEventListener("scroll", handleScroll);
  document.removeEventListener("scroll", handleScroll);
});
</script>

<style scoped>
/* 样式将在style.css中定义 */
</style>