<template>
  <div class="datagrand-kms-page">
    <!-- 主视觉区域 -->
    <section class="datagrand-kms-hero">
      <div class="datagrand-container">
        <div class="datagrand-kms-hero-content">
          <div class="datagrand-kms-hero-text">
            <h1 class="datagrand-kms-hero-title">智能知识管理系统（KMS）</h1>
            <p class="datagrand-kms-hero-desc">
              基于大语言大模型 +
              知识图谱构建企业级知识自动化、人性化的知识管理系统，帮助企业知识沉淀、流动，使组织知识资源获取、共享、应用和创新更加高效，提升企业整体知识管理水平，赋能企业构建知识驱动的核心竞争力。
            </p>
            <el-button class="datagrand-kms-hero-button">申请试用</el-button>
          </div>
        </div>
      </div>
    </section>

    <!-- 核心能力区域 -->
    <section
      class="datagrand-kms-core animate-on-scroll"
      :ref="registerElement"
    >
      <div class="datagrand-container">
        <h2 class="datagrand-kms-core-title">
          1基座+6大核心能力+N场景，塑造面向新一代的智能化KMS系统
        </h2>

        <!-- 图片区域 -->
        <div class="datagrand-kms-core-images">
          <div class="datagrand-kms-core-image-item">
            <img src="/images/products/kms/kms-2-1.png" alt="基础与高级功能" />
          </div>
          <div class="datagrand-kms-core-image-item">
            <img src="/images/products/kms/first.png" alt="核心功能" />
          </div>
          <div class="datagrand-kms-core-image-item">
            <img src="/images/products/kms/kms-2-2.png" alt="行业与场景应用" />
          </div>
        </div>

        <!-- 底部容器 -->
        <div class="datagrand-kms-core-bottom">
          <h3 class="datagrand-kms-core-bottom-title">曹植大语言模型基座</h3>
          <div class="datagrand-kms-core-bottom-content">
            <div class="datagrand-kms-core-bottom-image">
              <img
                src="/images/products/kms/kms-2-3.png"
                alt="量子智能对象"
                width="253px"
                height="243px"
              />
            </div>
            <div class="datagrand-kms-core-bottom-items">
              <div class="datagrand-kms-core-bottom-item">
                <div class="content-title">垂直</div>
                <div class="content-desc">金融、制造、政务等多行业领域模型</div>
              </div>
              <div class="datagrand-kms-core-bottom-item">
                <div class="content-title">专用</div>
                <div class="content-desc">私有化部署，保障数据安全</div>
              </div>
              <div class="datagrand-kms-core-bottom-item">
                <div class="content-title">国产</div>
                <div class="content-desc">面向自主，数据溯源法治自主</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 知识创建和组织区域 -->
    <section
      class="datagrand-kms-creation animate-on-scroll"
      :ref="registerElement"
    >
      <div class="datagrand-container">
        <div class="datagrand-kms-creation-content">
          <h2 class="datagrand-kms-creation-title">
            标准、快捷、易用的知识创建和组织
          </h2>
          <p class="datagrand-kms-creation-desc">
            利用达观曹植大模型和知识图谱强大基础，用户可以更有效创建、组织和获取知识。通过个性化的知识沉淀，提升了系统的使用价值，从而塑造了一个知识驱动的功能循环。
          </p>
          <div class="datagrand-kms-creation-image">
            <img
              src="/images/products/kms/block-2-bottom.png"
              alt="知识创建和组织"
            />
          </div>
        </div>
      </div>
    </section>

    <!-- 智能知识搜索区域 -->
    <section
      class="datagrand-kms-search animate-on-scroll"
      :ref="registerElement"
    >
      <div class="datagrand-container">
        <div class="datagrand-kms-search-content">
          <h2 class="datagrand-kms-search-title">
            多模型、多策略组合的智能知识搜索
          </h2>
          <p class="datagrand-kms-search-desc">
            支持多种知识搜索模式，实现企业级知识快速、精准地找到目标知识，显著提升用户知识获取的效率和效果
          </p>
          <div class="datagrand-kms-search-images">
            <div class="datagrand-kms-search-image-item">
              <img src="/images/products/kms/kms-4-1.png" alt="丰富搜索组件" />
            </div>
            <div class="datagrand-kms-search-image-item">
              <img src="/images/products/kms/kms-4-2.png" alt="阅读理解搜索" />
            </div>
            <div class="datagrand-kms-search-image-item">
              <img src="/images/products/kms/kms-4-3.png" alt="知识图谱搜索" />
            </div>
          </div>
          <el-button class="datagrand-kms-search-button">了解更多 →</el-button>
        </div>
      </div>
    </section>

    <!-- 企业知识问答区域 -->
    <section class="datagrand-kms-qna animate-on-scroll" :ref="registerElement">
      <div class="datagrand-container">
        <div class="datagrand-kms-qna-content">
          <h2 class="datagrand-kms-qna-title">
            高效、精准、可视化的企业知识问答、探索和分析
          </h2>
          <div class="datagrand-kms-qna-image">
            <img
              src="/images/products/kms/kms-5-2.png"
              alt="企业知识问答"
              width="1024px"
              height="427px"
            />
          </div>
        </div>
      </div>
    </section>

    <!-- 知识脉络区域 -->
    <section
      class="datagrand-kms-knowledge-network animate-on-scroll"
      :ref="registerElement"
    >
      <div class="datagrand-container">
        <div class="datagrand-kms-knowledge-network-content">
          <h2 class="datagrand-kms-knowledge-network-title">
            构建知识脉络，助力知识推荐和隐性知识发现
          </h2>
          <p class="datagrand-kms-knowledge-network-desc">
            通过知识节点与节点之间的关联，基于AI技术建立知识间的关联关系，帮助企业在知识获取的同时，发现知识的隐性关联
          </p>
          <div class="datagrand-kms-knowledge-network-images">
            <div class="datagrand-kms-knowledge-network-image-item">
              <img src="/images/products/kms/kms-6-2.png" alt="知识脉络" />
            </div>
            <div class="datagrand-kms-knowledge-network-image-item">
              <img src="/images/products/kms/kms-6-3.png" alt="知识推荐" />
            </div>
          </div>
          <el-button class="datagrand-kms-search-button">了解更多 →</el-button>
        </div>
      </div>
    </section>

    <!-- 企业知识解析区域 -->
    <section
      class="datagrand-kms-knowledge-analysis animate-on-scroll"
      :ref="registerElement"
    >
      <div class="datagrand-container">
        <div class="datagrand-kms-knowledge-analysis-content">
          <h2 class="datagrand-kms-knowledge-analysis-title">
            全面、智能、动态的企业知识解析、利用和生成平台
          </h2>
          <div class="datagrand-kms-knowledge-analysis-items">
            <div class="datagrand-kms-knowledge-analysis-item">
              <img
                src="/images/products/kms/kms-7-2.png"
                alt="智能文档解析"
                width="256px"
                height="170px"
              />
              <h3 class="datagrand-kms-knowledge-analysis-item-title">
                智能文档解析
              </h3>
              <p class="datagrand-kms-knowledge-analysis-item-desc">
                高效率文本审阅
              </p>
            </div>
            <div class="datagrand-kms-knowledge-analysis-item">
              <img
                src="/images/products/kms/kms-7-3.png"
                alt="隐性知识分析"
                width="256px"
                height="170px"
              />
              <h3 class="datagrand-kms-knowledge-analysis-item-title">
                隐性知识分析
              </h3>
              <p class="datagrand-kms-knowledge-analysis-item-desc">
                深度挖掘企业知识
              </p>
            </div>
            <div class="datagrand-kms-knowledge-analysis-item">
              <img
                src="/images/products/kms/kms-7-4.png"
                alt="智能文档翻译"
                width="256px"
                height="170px"
              />
              <h3 class="datagrand-kms-knowledge-analysis-item-title">
                智能文档翻译
              </h3>
              <p class="datagrand-kms-knowledge-analysis-item-desc">
                10+语言互译
              </p>
            </div>
            <div class="datagrand-kms-knowledge-analysis-item">
              <img
                src="/images/products/kms/kms-7-5.png"
                alt="智能辅助写作"
                width="256px"
                height="170px"
              />
              <h3 class="datagrand-kms-knowledge-analysis-item-title">
                智能辅助写作
              </h3>
              <p class="datagrand-kms-knowledge-analysis-item-desc">
                数十种文本自动写作
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 知识逻辑区域 -->
    <section
      class="datagrand-kms-knowledge-logic animate-on-scroll"
      :ref="registerElement"
    >
      <div class="datagrand-container">
        <div class="datagrand-kms-knowledge-logic-content">
          <h2 class="datagrand-kms-knowledge-logic-title">
            将知识的逻辑变得更清晰
          </h2>
          <p class="datagrand-kms-knowledge-logic-desc">
            通过可视化方式直观展现知识的概念、关系和逻辑，帮助人们更好地理解和利用知识，提高个人和组织学习与创造的能力
          </p>
          <div class="datagrand-kms-knowledge-logic-items">
            <div class="datagrand-kms-knowledge-logic-item">
              <img
                src="/images/products/kms/kms-8-1.png"
                alt="思维导图"
                width="378px"
                height="210px"
              />
              <h3 class="datagrand-kms-knowledge-logic-item-title">思维导图</h3>
              <p class="datagrand-kms-knowledge-logic-item-desc">
                将知识逻辑导向更清晰
              </p>
            </div>
            <div class="datagrand-kms-knowledge-logic-item">
              <img
                src="/images/products/kms/kms-8-2.png"
                alt="流程图"
                width="378px"
                height="210px"
              />
              <h3 class="datagrand-kms-knowledge-logic-item-title">流程图</h3>
              <p class="datagrand-kms-knowledge-logic-item-desc">
                将知识转换为业务流程
              </p>
            </div>
            <div class="datagrand-kms-knowledge-logic-item">
              <img
                src="/images/products/kms/kms-8-3.png"
                alt="矩阵图"
                width="378px"
                height="210px"
              />
              <h3 class="datagrand-kms-knowledge-logic-item-title">矩阵图</h3>
              <p class="datagrand-kms-knowledge-logic-item-desc">
                标识知识业务分类
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 产品优势区域 -->
    <section
      class="datagrand-kms-product-advantages animate-on-scroll"
      :ref="registerElement"
    >
      <div class="datagrand-container">
        <div class="datagrand-kms-product-advantages-content">
          <h2 class="datagrand-kms-product-advantages-title">产品优势</h2>
          <div class="datagrand-kms-product-advantages-items">
            <div class="datagrand-kms-product-advantages-item">
              <img
                src="/images/products/kms/kms-9-2.png"
                alt="曹植大语言模型"
                width="63px"
                height="63px"
              />
              <h3 class="datagrand-kms-product-advantages-item-title">
                "曹植"大语言模型底座，知识发现更全面
              </h3>
              <p class="datagrand-kms-product-advantages-item-desc">
                从大量协议、文档、数据中快速分类和提取，由机器自动总结要点
              </p>
            </div>
            <div class="datagrand-kms-product-advantages-item">
              <img
                src="/images/products/kms/kms-9-3.png"
                alt="知识图谱技术"
                width="63px"
                height="63px"
              />
              <h3 class="datagrand-kms-product-advantages-item-title">
                利用达观知识图谱技术，扩展知识价值边界
              </h3>
              <p class="datagrand-kms-product-advantages-item-desc">
                结合NLP技术，深度理解知识内容，构建知识间的关联关系，实现知识价值的最大化
              </p>
            </div>
            <div class="datagrand-kms-product-advantages-item">
              <img
                src="/images/products/kms/kms-9-4.png"
                alt="OCR技术"
                width="63px"
                height="63px"
              />
              <h3 class="datagrand-kms-product-advantages-item-title">
                自研OCR技术，智能文档检索
              </h3>
              <p class="datagrand-kms-product-advantages-item-desc">
                支持Word、PDF、Excel、图片等二十多种文件格式，实现文档内容的智能识别和检索
              </p>
            </div>
            <div class="datagrand-kms-product-advantages-item">
              <img
                src="/images/products/kms/kms-9-5.png"
                alt="数据采集服务"
                width="63px"
                height="63px"
              />
              <h3 class="datagrand-kms-product-advantages-item-title">
                矩站定向的内部数据同步和数据采集定制服务
              </h3>
              <p class="datagrand-kms-product-advantages-item-desc">
                企业内部结构化和非结构化数据的同步与管理，外部知识的定向采集与集成，实现知识的全面覆盖
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 了解更多区域 -->
    <KnowledgeMore :title="'了解更多'" :items="knowledgeMoreItems" />
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from "vue";
import KnowledgeMore from "../../components/KnowledgeMore.vue";

// 了解更多数据
const knowledgeMoreItems = ref([
  {
    image: "/images/products/kms/kms1df5f3a5.jpg",
    title: "达观智能知识管理系统全方位构建知识管理防线",
    description:
      "知识合管理围绕组织和提高企业数字化和信息化的目标，企业内部每天都在产生大量知识和信息，如何有效的管理和利用这些知识，使其转化为企业的核心竞争力，已经成为现代企业管理中的一个关键挑战。",
  },
  {
    image: "/images/products/kms/kms206f3d64.jpg",
    title: "达观工业知识管理系统率先运用大模型助力智能能制造提效增效",
    description:
      "达观智能知识管理系统（简称KMS）作为新一代的智能知识管理系统，融入了大语言模型等先进的AI技术，通过自动化、智能化的方式，帮助企业构建、管理和利用知识资产，提高组织的效率和创新能力。",
  },
  {
    image: "/images/products/kms/kms366a0f46.jpeg",
    title: "达观发布新一代知识管理系统，率先将大模型用于智能知识管理",
    description:
      "随着AGI技术为代表的人工智能技术的快速发展，为了保持更多的适应性，组织必须不断学习和进化，不断更新其知识基础。企业知识管理作为组织学习和进化的重要组成部分，其重要性日益凸显。",
  },
]);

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
  transform: translateY(30px);
  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
}

.animate-in {
  opacity: 1;
  transform: translateY(0);
}

/* 文字动画 */
.text-animate {
  opacity: 0;
  transform: translateY(20px);
  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
  transition-delay: 0.2s;
}

/* 图片动画 */
.image-animate {
  opacity: 0;
  transform: scale(0.9);
  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
  transition-delay: 0.4s;
}

/* 卡片动画 */
.card-animate {
  opacity: 0;
  transform: translateY(30px);
  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
}

.card-animate:nth-child(1) {
  transition-delay: 0.2s;
}

.card-animate:nth-child(2) {
  transition-delay: 0.4s;
}

.card-animate:nth-child(3) {
  transition-delay: 0.6s;
}
/* 主视觉区域 */
.datagrand-kms-hero {
  height: 620px;
  background: url(/images/products/kms/index-kms-new-banner-v2-824.png)
    no-repeat center center;
  background-size: cover;
  padding-top: 150px;
  padding-left: 120px;
}

.datagrand-kms-hero-content {
  display: flex;
  width: 100%;
  max-width: 1200px;
}

.datagrand-kms-hero-text {
  flex: 0 0 50%;
  text-align: left;
  color: #fff;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  padding-left: 20px;
  max-width: 500px;
}

.datagrand-kms-hero-title {
  font-size: 36px;
  font-family: PingFangSC, sans-serif;
  font-weight: 500;
  margin-bottom: 20px;
  line-height: 1.2;
}

.datagrand-kms-hero-desc {
  font-size: 16px;
  font-family: PingFangSC, sans-serif;
  font-weight: 400;
  line-height: 1.6;
  margin-bottom: 30px;
  max-width: 600px;
}

.datagrand-kms-hero-button {
  width: 120px;
  height: 40px;
  background: #0069ff;
  border: none;
  color: #fff;
  font-size: 14px;
  font-family: PingFangSC, sans-serif;
  font-weight: 400;
  cursor: pointer;
  transition: background-color 0.3s;
}

.datagrand-kms-hero-button:hover {
  background: #1890ff;
  border: none;
  color: #fff;
}

.datagrand-kms-hero-image {
  flex: 1;
  display: flex;
  justify-content: flex-end;
  align-items: center;
}

.datagrand-kms-hero-image img {
  max-width: 100%;
  height: auto;
  border: none;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .datagrand-kms-hero-content {
    flex-direction: column;
  }

  .datagrand-kms-hero-text {
    margin-right: 0;
    margin-bottom: 40px;
    align-items: flex-start;
  }

  .datagrand-kms-hero-desc {
    margin: 0 0 30px;
  }

  .datagrand-kms-hero-image {
    justify-content: center;
  }
}

@media (max-width: 768px) {
  .datagrand-kms-hero {
    height: auto;
    padding: 60px 0;
  }

  .datagrand-kms-hero-title {
    font-size: 28px;
  }

  .datagrand-kms-hero-desc {
    font-size: 14px;
    max-width: 400px;
  }

  .datagrand-kms-hero-text {
    align-items: flex-start;
  }
}

/* 核心能力区域 */
.datagrand-kms-core {
  padding: 60px 0;
  background: url(/images/products/kms/block_01_background.png) no-repeat center
    center;
  background-size: cover;
}

.datagrand-kms-core-title {
  font-size: 24px;
  font-family: PingFangSC, sans-serif;
  font-weight: 500;
  color: #333;
  text-align: center;
  margin-bottom: 40px;
}

/* 图片区域 */
.datagrand-kms-core-images {
  display: flex;
  flex-direction: row;
  justify-content: center;
  align-items: center;
  gap: 20px;
  margin-bottom: 40px;
}

.datagrand-kms-core-image-item {
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center;
}

.datagrand-kms-core-image-item img {
  max-width: 100%;
  height: auto;
  border: none;
}

/* 底部容器 */
.datagrand-kms-core-bottom {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.datagrand-kms-core-bottom-title {
  font-size: 20px;
  font-family: PingFangSC, sans-serif;
  font-weight: 500;
  color: #333;
  margin-bottom: 30px;
}

.datagrand-kms-core-bottom-content {
  display: flex;
  flex-direction: row;
  justify-content: center;
  align-items: center;
  gap: 40px;
}

.datagrand-kms-core-bottom-image {
  flex: 0 0 auto;
}

.datagrand-kms-core-bottom-image img {
  max-width: 100%;
  height: auto;
  border: none;
}

.datagrand-kms-core-bottom-items {
  flex: 1;
  display: flex;
  flex-direction: row;
  justify-content: space-around;
  align-items: center;
  gap: 20px;
}

.datagrand-kms-core-bottom-item {
  flex: 1;
  background-color: #f0f0f0;
  padding: 20px;
  border-radius: 8px;
  text-align: center;
  background-size: cover;
  background-position: center;
}

.content-title {
  font-size: 18px;
  font-family: PingFangSC, sans-serif;
  font-weight: 500;
  color: #333;
  margin-bottom: 10px;
}

.content-desc {
  font-size: 14px;
  font-family: PingFangSC, sans-serif;
  font-weight: 400;
  color: #666;
  line-height: 1.5;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .datagrand-kms-core-images {
    flex-direction: column;
    gap: 30px;
  }

  .datagrand-kms-core-bottom-content {
    flex-direction: column;
    gap: 30px;
  }

  .datagrand-kms-core-bottom-items {
    flex-direction: column;
    width: 100%;
  }

  .datagrand-kms-core-bottom-item {
    width: 100%;
    max-width: 300px;
  }
}

@media (max-width: 768px) {
  .datagrand-kms-core {
    padding: 40px 0;
  }

  .datagrand-kms-core-title {
    font-size: 20px;
  }

  .datagrand-kms-core-bottom-title {
    font-size: 18px;
  }

  .content-title {
    font-size: 16px;
  }

  .content-desc {
    font-size: 12px;
  }
}

/* 知识创建和组织区域样式 */
.datagrand-kms-creation {
  padding: 60px 0;
  background-image: url("/images/products/kms/kms-bg-3.png");
  background-size: cover;
  background-position: center;
  text-align: center;
  color: #fff;
}

.datagrand-kms-creation-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.datagrand-kms-creation-title {
  font-size: 28px;
  font-weight: 500;
  margin-bottom: 20px;
  color: #fff;
}

.datagrand-kms-creation-desc {
  text-align: center;
  margin-top: 10px;
  margin-bottom: 38px;
  height: 14px;
  font-size: 14px;
  font-weight: 400;
  opacity: 0.7;
  color: #ccc;
}

.datagrand-kms-creation-image {
  margin-top: 40px;
}

.datagrand-kms-creation-image img {
  max-width: 100%;
  height: auto;
  display: inline-block;
  max-width: 1200px;
  height: 495px;
  border: none;
  margin: 40px auto 0;
}

@media (max-width: 768px) {
  .datagrand-kms-creation {
    padding: 40px 0;
  }

  .datagrand-kms-creation-title {
    font-size: 24px;
  }

  .datagrand-kms-creation-desc {
    font-size: 14px;
  }
}

/* 智能知识搜索区域样式 */
.datagrand-kms-search {
  padding: 60px 0;
  text-align: center;
  background-color: #f5f5f5;
}

.datagrand-kms-search-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.datagrand-kms-search-title {
  font-size: 28px;
  font-weight: 500;
  margin-bottom: 20px;
  color: #333;
}

.datagrand-kms-search-desc {
  font-size: 16px;
  line-height: 24px;
  margin-bottom: 40px;
  color: #666;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
}

.datagrand-kms-search-images {
  display: flex;
  justify-content: center;
  gap: 30px;
  margin-bottom: 40px;
}

.datagrand-kms-search-image-item {
  flex: 1;
  max-width: 380px;
}

.datagrand-kms-search-image-item img {
  max-width: 100%;
  height: auto;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.datagrand-kms-search-button {
  display: flex;
  place-self: flex-end;
  background-color: #0069ff;
  color: #fff;
  border: none;
  padding: 10px 20px;
  font-size: 14px;
  border-radius: 4px;
  cursor: pointer;
  transition: background-color 0.3s;
}

.datagrand-kms-search-button:hover {
  background-color: #1890ff;
  border: none;
  color: #fff;
}

@media (max-width: 1200px) {
  .datagrand-kms-search-images {
    flex-direction: column;
    align-items: center;
  }

  .datagrand-kms-search-image-item {
    max-width: 100%;
  }
}

@media (max-width: 768px) {
  .datagrand-kms-search {
    padding: 40px 0;
  }

  .datagrand-kms-search-title {
    font-size: 24px;
  }

  .datagrand-kms-search-desc {
    font-size: 14px;
  }
}

/* 企业知识问答区域样式 */
.datagrand-kms-qna {
  padding: 60px 0;
  text-align: center;
  background: url(/images/products/kms/kms-5-1.png) no-repeat center center;
  background-size: cover;
  color: #fff;
}

.datagrand-kms-qna-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.datagrand-kms-qna-title {
  font-size: 28px;
  font-weight: 500;
  margin-bottom: 40px;
  color: #fff;
}

.datagrand-kms-qna-image {
  display: flex;
  justify-content: center;
  align-items: center;
}

.datagrand-kms-qna-image img {
  max-width: 100%;
  height: auto;
}

@media (max-width: 768px) {
  .datagrand-kms-qna {
    padding: 40px 0;
  }

  .datagrand-kms-qna-title {
    font-size: 24px;
  }
}

/* 知识脉络区域样式 */
.datagrand-kms-knowledge-network {
  padding: 60px 0;
  text-align: center;
  background: url(/images/products/kms/kms-6-1.png) no-repeat center center;
  background-size: cover;
  color: #333;
}

.datagrand-kms-knowledge-network-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.datagrand-kms-knowledge-network-title {
  font-size: 28px;
  font-weight: 500;
  margin-bottom: 20px;
  color: #333;
}

.datagrand-kms-knowledge-network-desc {
  font-size: 16px;
  line-height: 24px;
  margin-bottom: 40px;
  color: #666;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
}

.datagrand-kms-knowledge-network-images {
  display: flex;
  justify-content: center;
  gap: 30px;
  margin-bottom: 40px;
}

.datagrand-kms-knowledge-network-image-item {
  flex: 1;
  max-width: 500px;
}

.datagrand-kms-knowledge-network-image-item img {
  max-width: 100%;
  height: auto;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

@media (max-width: 1200px) {
  .datagrand-kms-knowledge-network-images {
    flex-direction: column;
    align-items: center;
  }

  .datagrand-kms-knowledge-network-image-item {
    max-width: 100%;
  }
}

@media (max-width: 768px) {
  .datagrand-kms-knowledge-network {
    padding: 40px 0;
  }

  .datagrand-kms-knowledge-network-title {
    font-size: 24px;
  }

  .datagrand-kms-knowledge-network-desc {
    font-size: 14px;
  }
}

/* 企业知识解析区域样式 */
.datagrand-kms-knowledge-analysis {
  padding: 60px 0;
  text-align: center;
  background: url(/images/products/kms/kms-7-1.png) no-repeat center center;
  background-size: cover;
  color: #fff;
}

.datagrand-kms-knowledge-analysis-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.datagrand-kms-knowledge-analysis-title {
  font-size: 28px;
  font-weight: 500;
  margin-bottom: 40px;
  color: #fff;
}

.datagrand-kms-knowledge-analysis-items {
  display: flex;
  flex-wrap: nowrap;
  justify-content: center;
  gap: 30px;
}

.datagrand-kms-knowledge-analysis-item {
  width: 292px;
  height: 300px;
  text-align: center;
  background-color: rgba(86, 134, 252, 0.12);
  padding: 20px;
  border-radius: 8px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

.datagrand-kms-knowledge-analysis-item img {
  max-width: 100%;
  height: auto;
  margin-bottom: 20px;
}

.datagrand-kms-knowledge-analysis-item-title {
  font-size: 18px;
  font-weight: 500;
  margin-bottom: 10px;
  color: #fff;
}

.datagrand-kms-knowledge-analysis-item-desc {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
}

@media (max-width: 1200px) {
  .datagrand-kms-knowledge-analysis-items {
    flex-direction: column;
    align-items: center;
  }

  .datagrand-kms-knowledge-analysis-item {
    width: 100%;
    max-width: 292px;
  }
}

@media (max-width: 768px) {
  .datagrand-kms-knowledge-analysis {
    padding: 40px 0;
  }

  .datagrand-kms-knowledge-analysis-title {
    font-size: 24px;
  }
}

/* 知识逻辑区域样式 */
.datagrand-kms-knowledge-logic {
  padding: 60px 0;
  text-align: center;
  background-color: #f5f5f5;
  color: #333;
}

.datagrand-kms-knowledge-logic-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.datagrand-kms-knowledge-logic-title {
  font-size: 28px;
  font-weight: 500;
  margin-bottom: 20px;
  color: #333;
}

.datagrand-kms-knowledge-logic-desc {
  font-size: 16px;
  line-height: 24px;
  margin-bottom: 40px;
  color: #666;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
}

.datagrand-kms-knowledge-logic-items {
  display: flex;
  justify-content: center;
  gap: 30px;
  flex-wrap: wrap;
}

.datagrand-kms-knowledge-logic-item {
  flex: 1;
  max-width: 378px;
  text-align: center;
}

.datagrand-kms-knowledge-logic-item img {
  max-width: 100%;
  height: auto;
  margin-bottom: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.datagrand-kms-knowledge-logic-item-title {
  font-size: 18px;
  font-weight: 500;
  margin-bottom: 10px;
  color: #333;
}

.datagrand-kms-knowledge-logic-item-desc {
  font-size: 14px;
  color: #666;
  margin-bottom: 0;
}

@media (max-width: 1200px) {
  .datagrand-kms-knowledge-logic-items {
    flex-direction: column;
    align-items: center;
  }

  .datagrand-kms-knowledge-logic-item {
    max-width: 100%;
  }
}

@media (max-width: 768px) {
  .datagrand-kms-knowledge-logic {
    padding: 40px 0;
  }

  .datagrand-kms-knowledge-logic-title {
    font-size: 24px;
  }

  .datagrand-kms-knowledge-logic-desc {
    font-size: 14px;
  }
}

/* 产品优势区域样式 */
.datagrand-kms-product-advantages {
  padding: 60px 0;
  text-align: center;
  background: url(/images/products/kms/kms-9-1.png) no-repeat center center;
  background-size: cover;
  color: #fff;
}

.datagrand-kms-product-advantages-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.datagrand-kms-product-advantages-title {
  font-size: 28px;
  font-weight: 500;
  margin-bottom: 40px;
  color: #fff;
}

.datagrand-kms-product-advantages-items {
  display: flex;
  justify-content: center;
  gap: 30px;
  flex-wrap: nowrap;
  overflow-x: auto;
  padding-bottom: 20px;
}

.datagrand-kms-product-advantages-item {
  flex: 1;
  min-width: 250px;
  text-align: center;
  padding: 0 10px;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.datagrand-kms-product-advantages-item img {
  width: 63px;
  height: 63px;
  margin-bottom: 20px;
}

.datagrand-kms-product-advantages-item-title {
  font-size: 16px;
  font-weight: 500;
  margin-bottom: 10px;
  color: #fff;
  line-height: 1.4;
}

.datagrand-kms-product-advantages-item-desc {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
  line-height: 1.6;
}

@media (max-width: 1200px) {
  .datagrand-kms-product-advantages-items {
    justify-content: flex-start;
  }
}

@media (max-width: 768px) {
  .datagrand-kms-product-advantages {
    padding: 40px 0;
  }

  .datagrand-kms-product-advantages-title {
    font-size: 24px;
  }

  .datagrand-kms-product-advantages-item {
    min-width: 200px;
  }

  .datagrand-kms-product-advantages-item-title {
    font-size: 14px;
  }

  .datagrand-kms-product-advantages-item-desc {
    font-size: 12px;
  }
}
</style>