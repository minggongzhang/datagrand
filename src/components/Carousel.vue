<template>
  <section class="datagrand-index-banner datagrand-banner-container">
    <ul
      class="datagrand-swiper-wrapper"
      ref="swiperWrapper"
      :style="wrapperStyle"
    >
      <li
        class="datagrand-swiper-slide"
        v-for="(slide, index) in slides"
        :key="index"
        :style="{ width: slideWidth + 'px', height: '560px' }"
      >
        <div class="datagrand-banner-img-box">
          <img
            :src="slide.image"
            :alt="slide.title"
            class="datagrand-banner-pc datagrand-banner-lazy"
          />
          <div
            class="datagrand-banner-content"
            v-if="slide.title || slide.description"
          >
            <h3 class="datagrand-banner-title">{{ slide.title }}</h3>
            <p class="datagrand-banner-description">
              {{ slide.description }}
            </p>
          </div>
          <el-button
            :href="slide.link"
            target="_blank"
            type="primary"
            class="datagrand-banner-btn"
            v-if="slide.showBtn"
          >
            {{ slide.btnText }}
          </el-button>
        </div>
      </li>
    </ul>

    <!-- 导航按钮 -->
    <div class="datagrand-swiper-button-prev" @click="prevSlide"></div>
    <div class="datagrand-swiper-button-next" @click="nextSlide"></div>

    <!-- 推荐产品和认证区域 -->
    <div
      class="datagrand-row datagrand-banner datagrand-showlist datagrand-hidden-phone"
    >
      <a href="/products/kms/" class="datagrand-showlist-container">
        <div class="datagrand-showlist-desc">推荐产品</div>
        <div class="datagrand-showlist-title">智能知识管理系统(KMS)</div>
      </a>
      <a class="datagrand-showlist-container">
        <div class="datagrand-showlist-title">上海市专精特新企业</div>
      </a>
      <a
        href="https://www.datagrand.com/blog/%E5%85%A8%E7%90%83%E8%BD%AF%E4%BB%B6%E9%A2%86%E5%9F%9F%E6%9C%80%E9%AB%98%E7%BA%A7%E5%88%AB%E8%AE%A4%E8%AF%81cmmi5%E9%80%9A%E8%BF%87%EF%BC%81%E8%BE%BE%E8%A7%82%E6%95%B0%E6%8D%AE%E7%A0%94%E5%8F%91.html"
        class="datagrand-showlist-container"
      >
        <div class="datagrand-showlist-desc">软件成熟度</div>
        <div class="datagrand-showlist-title">CMMI5最高等级认证</div>
      </a>
    </div>
  </section>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue';

// 轮播图数据
const slides = ref([
  {
    image: "/images/swiper/1-kms-banner.png",
    title: "",
    description: "",
    link: "#kms/",
    showBtn: true,
    btnText: "在线体验",
  },
  {
    image: "/images/swiper/2-aigc-new-banner-v3.webp",
    title: "",
    description: "",
    link: "#czqa/",
    showBtn: true,
    btnText: "在线体验",
  },
  {
    image: "/images/swiper/3-idps-new-banner-v4.png",
    title: "智能文档处理平台（IDPS）",
    description:
      "文档智能审阅系统采用自然语言处理技术、深度学习技术、计算机视觉等技术，打造全新的文档一体化处理系统，能自动抽取文档的关键信息、对比文档之间的差异、审核文档潜在风险、识别提取文档中的表格。现已广泛应用于金融、制造、通信、法律、审计、媒体、银行、政府等多种文字密集型行业，累计服务 100+企业，赋能企业文档流程自动化、自动化、智能化处理",
    link: "#idps/",
    showBtn: true,
    btnText: "在线体验",
  },
  {
    image: "/images/swiper/4-recommend-new-banner-v4.png",
    title: "智能推荐平台",
    description:
      '智能推荐平台基于前沿的人工智能算法和大数据挖掘技术，结合对行业场景的深度理解，进行智能地精准推荐，有效缓解 "信息过载" 和 "物调长尾" 问题，使得用户体验和核心经济技术指标得到大幅度提升，目前已服务20余个行业的上千家企业。',
    link: "#recommend/",
    showBtn: true,
    btnText: "在线体验",
  },
  {
    image: "/images/swiper/5-rpa-new-banner-v4.png",
    title: "达观智能 RPA 平台",
    description:
      "达观RPA深度融合先进的自研人工智能技术，实现企业业务流程自动化和智能辅助，极大提高了行业运营效率，已成功应用于材料申报、授信审核、系统操控、报表处理、票据分析等众多业务场景，有效降低文本处理流程中的人为错误风险，助力企业数字化升级。",
    link: "#rpa/",
    showBtn: true,
    btnText: "在线体验",
  },
]);

const currentSlide = ref(0);
const slideWidth = ref(1920);
let interval = null;
const swiperWrapper = ref(null);

// 计算属性
const wrapperStyle = computed(() => {
  return {
    width: slides.value.length * slideWidth.value + "px",
    height: "560px",
    transform: `translate3d(-${
      currentSlide.value * slideWidth.value
    }px, 0px, 0px)`,
    transitionDuration: "0.8s",
  };
});

// 方法
const updateSlideWidth = () => {
  // 尝试获取轮播图容器宽度，如果不存在则使用窗口宽度
  const container = document.querySelector(".datagrand-banner-container");
  if (container) {
    slideWidth.value = container.offsetWidth;
  } else {
    slideWidth.value = window.innerWidth;
  }
};

const startAutoSlide = () => {
  interval = setInterval(() => {
    nextSlide();
  }, 5000);
};

const goToSlide = (index) => {
  currentSlide.value = index;
  resetAutoSlide();
};

const nextSlide = () => {
  currentSlide.value = (currentSlide.value + 1) % slides.value.length;
  resetAutoSlide();
};

const prevSlide = () => {
  currentSlide.value =
    (currentSlide.value - 1 + slides.value.length) % slides.value.length;
  resetAutoSlide();
};

const resetAutoSlide = () => {
  if (interval) {
    clearInterval(interval);
    startAutoSlide();
  }
};

// 生命周期钩子
onMounted(() => {
  updateSlideWidth();
  startAutoSlide();
  window.addEventListener("resize", updateSlideWidth);
});

onBeforeUnmount(() => {
  if (interval) {
    clearInterval(interval);
  }
  window.removeEventListener("resize", updateSlideWidth);
});
</script>

<style scoped>
/* 样式将在style.css中定义 */
</style>