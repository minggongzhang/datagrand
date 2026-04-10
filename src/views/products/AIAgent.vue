<template>
  <div class="ai-agent-page">
    <!-- 主视觉区域 -->
    <section class="datagrand-product-hero">
      <div class="datagrand-container">
        <div class="datagrand-hero-content">
          <h1
            class="datagrand-hero-title animate-on-scroll"
            :ref="registerElement"
          >
            达观AI Agent智能体平台：全面聚合AI能力，助力企业数智化改革
          </h1>
        </div>
        <div class="datagrand-hero-image">
          <img
            src="/images/products/agent/banner-main.png"
            alt="AI Agent 智能体平台主视觉"
            class="animate-on-scroll"
            :ref="registerElement"
          />
        </div>
      </div>
    </section>

    <!-- 功能模块 1 -->
    <section class="datagrand-feature-section datagrand-feature-1">
      <div class="datagrand-container">
        <div class="datagrand-intro-content">
          <h2
            class="datagrand-section-title animate-on-scroll"
            :ref="registerElement"
          >
            全栈 AI 能力矩阵，赋能场景化智能落地
          </h2>
          <p
            class="datagrand-section-desc animate-on-scroll"
            :ref="registerElement"
          >
            整合语言大模型、OCR、智能解析等核心组件，持续接入主流 AI
            能力，构建灵活可扩展的智能任务处理体系
          </p>
          <div class="datagrand-intro-image">
            <img
              src="/images/products/agent/feature1-main.png"
              alt="AI能力矩阵主视觉"
              class="animate-on-scroll"
              :ref="registerElement"
            />
          </div>
        </div>
      </div>
    </section>

    <!-- 功能模块 2 -->
    <section class="datagrand-feature-section datagrand-feature-2">
      <div class="datagrand-container">
        <div class="datagrand-intro-content">
          <h2
            class="datagrand-section-title animate-on-scroll"
            :ref="registerElement"
          >
            智能工作流引擎，让业务流程「会思考、自驱动」
          </h2>
          <p
            class="datagrand-section-desc animate-on-scroll"
            :ref="registerElement"
          >
            可视化流程设计 + 智能决策引擎 +
            跨系统自动化，构建端到端业务闭环，释放流程数智化转型新动能
          </p>
          <div class="datagrand-intro-image">
            <img
              src="/images/products/agent/feature2-main.png"
              alt="智能工作流引擎主视觉"
              class="animate-on-scroll"
              :ref="registerElement"
            />
          </div>
        </div>
      </div>
    </section>

    <!-- 功能模块 3 -->
    <section class="datagrand-feature-section datagrand-feature-3">
      <div class="datagrand-container">
        <div class="datagrand-intro-content">
          <h2
            class="datagrand-section-title animate-on-scroll"
            :ref="registerElement"
          >
            知识资产活化引擎，构建企业专属智能体「智慧脑库」
          </h2>
          <p
            class="datagrand-section-desc animate-on-scroll"
            :ref="registerElement"
          >
            一站式接入内部知识库，打造可生长的企业级知识中枢，让智能体成为您的
            24 小时知识管家
          </p>
          <div class="datagrand-intro-image">
            <img
              src="/images/products/agent/feature3-main.png"
              alt="知识资产活化引擎主视觉"
              class="animate-on-scroll"
              :ref="registerElement"
            />
          </div>
        </div>
      </div>
    </section>

    <!-- 功能模块 4 -->
    <section class="datagrand-feature-section datagrand-feature-4">
      <div class="datagrand-container">
        <div class="datagrand-intro-content">
          <h2
            class="datagrand-section-title animate-on-scroll"
            :ref="registerElement"
          >
            对话即生产力，让智能体成为您的全天候智能助理
          </h2>
          <p
            class="datagrand-section-desc animate-on-scroll"
            :ref="registerElement"
          >
            自然语言驱动的人机协作新范式，支持多轮对话、意图理解与任务自动化，让业务需求「一说就懂，一令即行」
          </p>
          <div class="datagrand-intro-image">
            <img
              src="/images/products/agent/feature4-main.png"
              alt="对话即生产力主视觉"
              class="animate-on-scroll"
              :ref="registerElement"
            />
          </div>
        </div>
      </div>
    </section>

    <!-- 功能模块 5 -->
    <section class="datagrand-feature-section datagrand-feature-5">
      <div class="datagrand-container">
        <div class="datagrand-intro-content">
          <h2
            class="datagrand-section-title animate-on-scroll"
            :ref="registerElement"
          >
            全链路无缝集成生态，让「数字化系统」秒变「数智化中枢」
          </h2>
          <p
            class="datagrand-section-desc animate-on-scroll"
            :ref="registerElement"
          >
            支持
            URL/API/企微/钉钉/飞书等多模式集成，打破系统壁垒，构建「业务系统 ×
            智能体」的协同进化网络
          </p>
          <div class="datagrand-intro-image">
            <img
              src="/images/products/agent/feature5-main.png"
              alt="全链路无缝集成生态主视觉"
              class="animate-on-scroll"
              :ref="registerElement"
            />
          </div>
        </div>
      </div>
    </section>

    <!-- 功能模块 6 -->
    <section class="datagrand-feature-section datagrand-feature-6">
      <div class="datagrand-container">
        <div class="datagrand-intro-content">
          <h2
            class="datagrand-section-title animate-on-scroll"
            :ref="registerElement"
          >
            全行业智能体应用图谱，重新定义业务协作范式
          </h2>
          <p
            class="datagrand-section-desc animate-on-scroll"
            :ref="registerElement"
          >
            从政务服务到智能制造，看智能体如何成为千行百业的「数智化合伙人」
          </p>
          <div class="datagrand-intro-image">
            <img
              src="/images/products/agent/feature6-main.png"
              alt="全行业智能体应用图谱主视觉"
              class="animate-on-scroll"
              :ref="registerElement"
            />
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from "vue";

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
    rootMargin: "0px", // 边缘阈值
    threshold: 0.1, // 当元素10%进入视口时触发
  };

  // 创建Intersection Observer实例
  observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        // 当元素进入视口时，添加动画类
        entry.target.classList.add("animate-in");
        // 一旦元素被观察并添加了动画，可以停止观察它
        observer.unobserve(entry.target);
      }
    });
  }, options);

  // 观察所有需要动画的元素
  animateElements.value.forEach((element) => {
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
  transform: translateY(60px);
  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
}

.animate-in {
  opacity: 1;
  transform: translateY(0);
}

/* 主视觉区域 */
.datagrand-product-hero {
  padding: 80px 0;
  background: url("/images/products/agent/background-images/banner.png")
    no-repeat center center;
  background-size: cover;
}

.datagrand-hero-content {
  text-align: center;
  margin-bottom: 40px;
}

.datagrand-hero-title {
  font-size: 36px;
  font-weight: 700;
  color: #fff;
  line-height: 1.3;
  margin-bottom: 20px;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.8);
  display: inline-block;
}

.datagrand-hero-image {
  display: flex;
  justify-content: center;
}

.datagrand-hero-image img {
  max-width: 100%;
  height: auto;
  border-radius: 8px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
}

/* 功能模块区域 */
.datagrand-feature-section {
  padding: 80px 0;
  background-size: cover;
  background-repeat: no-repeat;
  background-position: center center;
}

.datagrand-feature-1 {
  background-image: url("/images/products/agent/background-images/feature1-bg.png");
}

.datagrand-feature-2 {
  background-image: url("/images/products/agent/background-images/feature2-bg.png");
}

.datagrand-feature-3 {
  background-image: url("/images/products/agent/background-images/feature3-bg.png");
}

.datagrand-feature-4 {
  background-image: url("/images/products/agent/background-images/feature4-bg.png");
}

.datagrand-feature-5 {
  background-image: url("/images/products/agent/background-images/feature5-bg.png");
}

.datagrand-feature-6 {
  background-image: url("/images/products/agent/background-images/feature6-bg.png");
}

.datagrand-intro-content {
  margin-bottom: 0;
}

.datagrand-section-title {
  font-size: 28px;
  font-weight: 600;
  color: #fff;
  margin-bottom: 20px;
  text-align: center;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.8);
  display: inline-block;
  margin-left: auto;
  margin-right: auto;
}

/* 为白色背景的section设置黑色字体 */
.datagrand-feature-2 .datagrand-section-title,
.datagrand-feature-4 .datagrand-section-title {
  color: #000;
  text-shadow: 0 2px 4px rgba(255, 255, 255, 0.8);
}

.datagrand-section-desc {
  font-size: 16px;
  color: #fff;
  line-height: 1.6;
  margin-bottom: 40px;
  text-align: center;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.8);
}

/* 为白色背景的section设置黑色字体 */
.datagrand-feature-2 .datagrand-section-desc,
.datagrand-feature-4 .datagrand-section-desc {
  color: #333;
  text-shadow: 0 1px 2px rgba(255, 255, 255, 0.8);
}

.datagrand-intro-image {
  display: flex;
  justify-content: center;
}

.datagrand-intro-image img {
  max-width: 100%;
  height: auto;
  border-radius: 8px;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.08);
}

/* 响应式设计 */
@media (max-width: 992px) {
  .datagrand-hero-title {
    font-size: 28px;
  }

  .datagrand-section-title {
    font-size: 24px;
  }
}

@media (max-width: 768px) {
  .datagrand-product-hero,
  .datagrand-product-intro,
  .datagrand-service-support {
    padding: 60px 0;
  }

  .datagrand-hero-title {
    font-size: 24px;
  }

  .datagrand-intro-content {
    margin-bottom: 60px;
  }
}
</style>