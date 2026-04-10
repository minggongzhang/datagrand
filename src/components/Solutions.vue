<template>
  <section class="datagrand-index-solution-showcase">
    <div class="datagrand-solution-showcase-container">
      <div class="datagrand-container">
        <h2 class="datagrand-solution-showcase-title">
          成熟领先的文本处理和智能知识管理解决方案
        </h2>
        <p class="datagrand-solution-showcase-desc">
          达观数据已定制多种行业解决方案，助力企业快速实现智能化升级
        </p>

        <!-- 解决方案展示容器 -->
        <div class="datagrand-solution-showcase-wrapper">
          <!-- 左箭头 -->
          <div
            class="datagrand-solution-arrow datagrand-solution-arrow-left"
            @click="scrollSolution(-1)"
          >
            <span class="datagrand-arrow-icon datagrand-arrow-left"></span>
          </div>

          <!-- 横向滚动解决方案列表 -->
          <div
            class="datagrand-solution-scroll-container"
            ref="solutionScrollContainer"
          >
            <div class="datagrand-solution-scroll-wrapper">
              <div
                class="datagrand-solution-card"
                v-for="(item, index) in solutionItems"
                :key="index"
                :style="{
                  backgroundImage: 'url(' + item.backgroundImage + ')',
                  backgroundSize: 'cover',
                  backgroundPosition: 'center',
                }"
              >
                <div class="datagrand-solution-card-content">
                  <h3 class="datagrand-solution-card-title">
                    {{ item.title }}
                  </h3>
                  <p class="datagrand-solution-card-desc">
                    {{ item.description }}
                  </p>
                  <a
                    :href="item.link"
                    target="_blank"
                    class="datagrand-solution-card-link"
                    >了解更多</a
                  >
                </div>
              </div>
            </div>
          </div>

          <!-- 右箭头 -->
          <div
            class="datagrand-solution-arrow datagrand-solution-arrow-right"
            @click="scrollSolution(1)"
          >
            <span class="datagrand-arrow-icon datagrand-arrow-right"></span>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref } from 'vue';

// 解决方案展示数据
const solutionItems = ref([
  {
    title: "银行业解决方案",
    description:
      "针对银行信用卡审批、保险理赔等场景，融合达观智能文档处理、智能知识管理等技术，实现业务流程自动化、智能化，提升处理效率，降低运营成本。",
    link: "#bank/",
    backgroundImage: "/images/index-solutions-01-v2.png",
  },
  {
    title: "证券业解决方案",
    description:
      "证券行业智能文档处理解决方案，利用OCR、NLP等技术，实现招股说明书、年报等文档的智能审阅、信息提取和风险识别，提升工作效率和准确性。",
    link: "#securities/",
    backgroundImage: "/images/index-solutions-02-v3.png",
  },
  {
    title: "智能财税解决方案",
    description:
      "从合同、票据、凭证、财报等各类财务文档中自动提取关键信息，实现财务流程自动化，降低人工错误率，提升财务处理效率。",
    link: "#finance/",
    backgroundImage: "/images/index-solutions-03-v2.png",
  },
  {
    title: "智能制造解决方案",
    description:
      "基于达观多个AI技术的智能解决方案，创新性实现知识管理、智能问答、智能推荐等功能，赋能制造业降本增效，加速数字化转型。",
    link: "#manufacture/",
    backgroundImage: "/images/index-solutions-04-v2.png",
  },
  {
    title: "智慧政务解决方案",
    description:
      "基于达观领先的人工智能技术，实现政务文档智能处理、政策智能问答、智能推荐等功能，提升政务服务效率和公众满意度。",
    link: "#government/",
    backgroundImage: "/images/index-solutions-07-v2.png",
  },
  {
    title: "能源行业解决方案",
    description:
      "为能源企业提供智能文档处理、知识管理、智能推荐等解决方案，助力能源企业数字化转型，提升运营效率和决策能力。",
    link: "#energy/",
    backgroundImage: "/images/index-solutions-09-v2.png",
  },
]);

const solutionScrollContainer = ref(null);

// 滚动解决方案列表
const scrollSolution = (direction) => {
  const container = document.querySelector(
    ".datagrand-solution-scroll-container"
  );
  if (container) {
    const scrollAmount = 812; // 2个卡片宽度 + 2个间距
    container.scrollBy({
      left: scrollAmount * direction,
      behavior: "smooth",
    });
  }
};
</script>

<style scoped>
/* 样式将在style.css中定义 */
</style>