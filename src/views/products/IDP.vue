<template>
  <div class="product-page">
    <!-- 第一区域：主视觉区域 -->
    <section class="datagrand-idp-hero">
      <div class="datagrand-idp-hero-content">
        <div class="datagrand-idp-hero-text">
          <h1
            class="datagrand-idp-hero-title animate-on-scroll"
            :ref="registerElement"
          >
            智能文档处理平台 (IDPS)
          </h1>
          <p
            class="datagrand-idp-hero-desc animate-on-scroll"
            :ref="registerElement"
          >
            达观智能文档处理平台（IDP）采用自然语言处理、深度学习、计算机视觉等技术，打造全新的文档一体化处理系统，能自动抽取文档的关键信息、对比文档之间的差异、审核文档潜在风险、识别提取文档中的表格。现已广泛应用于金融、制造、通信、法律、审计、媒体、银行、政府等多种文字密集型行业，累计服务超
            300 家企业，赋能企业文档流程化、自动化、智能化处理。
          </p>
          <button
            class="datagrand-idp-hero-button animate-on-scroll"
            :ref="registerElement"
          >
            申请试用
          </button>
        </div>
      </div>
    </section>

    <!-- 第二区域：产品功能 -->
    <section class="datagrand-idp-features">
      <div class="datagrand-idp-features-content">
        <h2
          class="datagrand-idp-features-title animate-on-scroll"
          :ref="registerElement"
        >
          智能文档处理平台产品功能
        </h2>
        <div class="datagrand-idp-features-image">
          <img
            src="/images/products/idp/idp-2-1.png"
            alt="产品功能"
            class="animate-on-scroll"
            :ref="registerElement"
          />
        </div>
      </div>
    </section>

    <!-- 第三区域：关键信息提取 -->
    <section class="datagrand-idp-key-info">
      <div class="datagrand-idp-key-info-content">
        <h2
          class="datagrand-idp-key-info-title animate-on-scroll"
          :ref="registerElement"
        >
          关键信息提取
        </h2>
        <p
          class="datagrand-idp-key-info-desc animate-on-scroll"
          :ref="registerElement"
        >
          自动提取文档内容的关键信息，协助企业人员完成自动填表、内容一致性检查等工作，让审阅过程更高效
        </p>
        <div class="datagrand-idp-key-info-images">
          <div class="datagrand-idp-key-info-image">
            <img
              src="/images/products/idp/idp-3-2.png"
              alt="关键信息提取1"
              class="animate-on-scroll"
              :ref="registerElement"
            />
          </div>
          <div class="datagrand-idp-key-info-image">
            <img
              src="/images/products/idp/idp-3-3.png"
              alt="关键信息提取2"
              class="animate-on-scroll"
              :ref="registerElement"
            />
          </div>
        </div>
      </div>
    </section>

    <!-- 第四区域：文档智能比对 -->
    <section class="datagrand-idp-document-compare">
      <div class="datagrand-idp-document-compare-content">
        <h2
          class="datagrand-idp-document-compare-title animate-on-scroll"
          :ref="registerElement"
        >
          文档智能比对
        </h2>
        <p
          class="datagrand-idp-document-compare-desc animate-on-scroll"
          :ref="registerElement"
        >
          智能比对文档差异信息，差异内容直观可见，导出结果精确可查，比对规则灵活配置
        </p>
        <div class="datagrand-idp-document-compare-image">
          <img
            src="/images/products/idp/idp-4-2.png"
            alt="文档智能比对"
            class="animate-on-scroll"
            :ref="registerElement"
          />
        </div>
      </div>
    </section>

    <!-- 第五区域：文档智能审核 -->
    <section class="datagrand-idp-document-audit">
      <div class="datagrand-idp-document-audit-content">
        <h2
          class="datagrand-idp-document-audit-title animate-on-scroll"
          :ref="registerElement"
        >
          文档智能审核
        </h2>
        <p
          class="datagrand-idp-document-audit-desc animate-on-scroll"
          :ref="registerElement"
        >
          基于海量文本语料库、审核规则、外界知识库（法规库），由浅及深的全面审阅文档，降低人工审阅纰漏
        </p>
        <div class="datagrand-idp-document-audit-image">
          <img
            src="/images/products/idp/idp-5-2.png"
            alt="文档智能审核"
            class="animate-on-scroll"
            :ref="registerElement"
          />
        </div>
      </div>
    </section>

    <!-- 第六区域：表格识别提取 -->
    <section class="datagrand-idp-table-recognition">
      <div class="datagrand-idp-table-recognition-content">
        <h2
          class="datagrand-idp-table-recognition-title animate-on-scroll"
          :ref="registerElement"
        >
          表格识别提取
        </h2>
        <p
          class="datagrand-idp-table-recognition-desc animate-on-scroll"
          :ref="registerElement"
        >
          智能解读不同格式文档，并实现扫描件与图片的表格识别与处理，提高业务人员处理文档效率
        </p>
        <div class="datagrand-idp-table-recognition-image">
          <img
            src="/images/products/idp/idp-6-2.png"
            alt="表格识别提取"
            class="animate-on-scroll"
            :ref="registerElement"
          />
        </div>
      </div>
    </section>

    <!-- 第七区域：智能合同管理 -->
    <section class="datagrand-idp-contract-management">
      <div class="datagrand-idp-contract-management-content">
        <h2
          class="datagrand-idp-contract-management-title animate-on-scroll"
          :ref="registerElement"
        >
          智能合同管理
        </h2>
        <p
          class="datagrand-idp-contract-management-desc animate-on-scroll"
          :ref="registerElement"
        >
          合同起草、审核、履约管理等合同全生命周期管理，唤醒企业合同资产
        </p>
        <div class="datagrand-idp-contract-management-image-container">
          <div class="datagrand-idp-contract-management-button">
            <button
              class="datagrand-idp-contract-management-btn animate-on-scroll"
              :ref="registerElement"
            >
              了解更多
            </button>
          </div>
          <div class="datagrand-idp-contract-management-image">
            <img
              src="/images/products/idp/idp-7-2.png"
              alt="智能合同管理"
              class="animate-on-scroll"
              :ref="registerElement"
            />
          </div>
        </div>
      </div>
    </section>

    <!-- 第九区域：了解更多 -->
    <div class="datagrand-idp-learn-more">
      <KnowledgeMore :title="'了解更多'" :items="learnMoreItems" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from "vue";
import KnowledgeMore from "../../components/KnowledgeMore.vue";

// 了解更多数据
const learnMoreItems = [
  {
    image: "/images/products/idp/idp-9-1.png",
    title: "达观智能文档比对数字化解决方案，助力合同风险管理",
    description:
      "力合同风险管理 一份合同从无到有，其中任何一个环节把控不到位，都可能导致合同纠纷甚至损失，传统合同管理需要花费大量成本进行把控，最后效果也往往不尽如人意，借助达观人工智能可以解决其中的很多问题...",
  },
  {
    image: "/images/products/idp/idp-9-2.png",
    title:
      "达观智能文档审阅系统，一键完成上百份合同信息自动化对比、录入与风险核查",
    description:
      "AI赋能，让机器“读懂”合同，达观智能文档审阅系统已在多家公司法务部门、合同管理部门、财务部门应用，获得客户的一致认可...",
  },
  {
    image: "/images/products/idp/idp-9-3.png",
    title: "达观文档智能分类系统，助力企业高效分拣业务文件",
    description:
      "达观智能文档分类基于自研人工智能技术，深入剖析文档结构特征，结合实际业务经验，着力于解决基数大、复杂度高的文档分拣工作，自动化处理多部门、多来源文档的分类，助力业务流程高效运转...",
  },
];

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
/* 主视觉区域 */
.datagrand-idp-hero {
  height: 600px;
  background: url(/images/products/idp/idp-1-1.png) no-repeat center center;
  background-size: cover;
  position: relative;
  display: flex;
  align-items: center;
  overflow: hidden;
}

.datagrand-idp-hero-content {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  /* padding: 0 80px; */
  position: relative;
  z-index: 1;
}

.datagrand-idp-hero-text {
  flex: 0 0 60%;
  max-width: 600px;
  text-align: left;
  color: #fff;
  position: relative;
  z-index: 2;
}

.datagrand-idp-hero-title {
  font-size: 36px;
  font-weight: 700;
  margin-bottom: 24px;
  line-height: 1.2;
}

.datagrand-idp-hero-desc {
  font-size: 16px;
  line-height: 1.5;
  margin-bottom: 32px;
  opacity: 0.9;
}

.datagrand-idp-hero-button {
  background-color: #1890ff;
  color: #fff;
  border: none;
  padding: 12px 24px;
  font-size: 16px;
  font-weight: 500;
  border-radius: 4px;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

.datagrand-idp-hero-button:hover {
  background-color: #40a9ff;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .datagrand-idp-hero {
    height: auto;
    min-height: 600px;
    padding: 100px 0;
  }

  .datagrand-idp-hero-content {
    padding: 0 40px;
  }

  .datagrand-idp-hero-text {
    flex: 0 0 100%;
    max-width: 100%;
  }

  .datagrand-idp-hero-title {
    font-size: 28px;
  }
}

/* 产品功能区域 */
.datagrand-idp-features {
  background-color: #f9fcfd;
  padding: 80px 0;
}

.datagrand-idp-features-content {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 80px;
  text-align: center;
}

.datagrand-idp-features-title {
  line-height: 50px;
  font-size: 30px;
  font-weight: 500;
  text-align: center;
  color: #252b3a;
  margin-bottom: 38px;
}

.datagrand-idp-features-image {
  height: 353px;
  display: flex;
  justify-content: center;
  align-items: center;
}

.datagrand-idp-features-image img {
  height: 100%;
  object-fit: contain;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .datagrand-idp-features {
    padding: 60px 0;
  }

  .datagrand-idp-features-content {
    padding: 0 40px;
  }

  .datagrand-idp-features-title {
    font-size: 24px;
    line-height: 40px;
    margin-bottom: 24px;
  }

  .datagrand-idp-features-image {
    height: auto;
    max-height: 353px;
  }

  .datagrand-idp-features-image img {
    width: 100%;
    height: auto;
  }
}

/* 关键信息提取区域 */
.datagrand-idp-key-info {
  background: url(/images/products/idp/idp-3-1.jpg) no-repeat center center;
  background-size: cover;
  padding: 80px 0;
  color: #fff;
}

.datagrand-idp-key-info-content {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 80px;
  text-align: center;
}

.datagrand-idp-key-info-title {
  font-size: 30px;
  font-weight: 500;
  margin-bottom: 24px;
  line-height: 1.2;
}

.datagrand-idp-key-info-desc {
  font-size: 16px;
  line-height: 1.5;
  margin-bottom: 48px;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
  opacity: 0.9;
}

.datagrand-idp-key-info-images {
  display: flex;
  justify-content: center;
  gap: 40px;
  align-items: center;
}

.datagrand-idp-key-info-image {
  flex: 0 0 calc(50% - 20px);
  height: 500px;
  display: flex;
  justify-content: center;
  align-items: center;
}

.datagrand-idp-key-info-image img {
  height: 100%;
  object-fit: contain;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .datagrand-idp-key-info {
    padding: 60px 0;
  }

  .datagrand-idp-key-info-content {
    padding: 0 40px;
  }

  .datagrand-idp-key-info-title {
    font-size: 24px;
  }

  .datagrand-idp-key-info-images {
    flex-direction: column;
    gap: 24px;
  }

  .datagrand-idp-key-info-image {
    flex: 0 0 100%;
    height: auto;
    max-height: 300px;
  }

  .datagrand-idp-key-info-image img {
    width: 100%;
    height: auto;
  }
}

/* 文档智能比对区域 */
.datagrand-idp-document-compare {
  background: url(/images/products/idp/idp-4-1.png) no-repeat center center;
  background-size: cover;
  padding: 80px 0;
  color: #252b3a;
}

.datagrand-idp-document-compare-content {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 80px;
  text-align: center;
}

.datagrand-idp-document-compare-title {
  font-size: 30px;
  font-weight: 500;
  margin-bottom: 24px;
  line-height: 1.2;
}

.datagrand-idp-document-compare-desc {
  font-size: 16px;
  line-height: 1.5;
  margin-bottom: 48px;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
}

.datagrand-idp-document-compare-image {
  width: 100%;
  max-width: 1200px;
  height: 550px;
  margin: 0 auto;
  display: flex;
  justify-content: center;
  align-items: center;
}

.datagrand-idp-document-compare-image img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .datagrand-idp-document-compare {
    padding: 60px 0;
  }

  .datagrand-idp-document-compare-content {
    padding: 0 40px;
  }

  .datagrand-idp-document-compare-title {
    font-size: 24px;
  }

  .datagrand-idp-document-compare-image {
    width: 100%;
    height: auto;
    max-height: 550px;
  }

  .datagrand-idp-document-compare-image img {
    width: 100%;
    height: auto;
  }
}

/* 文档智能审核区域 */
.datagrand-idp-document-audit {
  background: url(/images/products/idp/idp-5-1.png) no-repeat center center;
  background-size: cover;
  padding: 80px 0;
  color: #fff;
}

.datagrand-idp-document-audit-content {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 80px;
  text-align: center;
}

.datagrand-idp-document-audit-title {
  font-size: 30px;
  font-weight: 500;
  margin-bottom: 24px;
  line-height: 1.2;
}

.datagrand-idp-document-audit-desc {
  font-size: 16px;
  line-height: 1.5;
  margin-bottom: 48px;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
  opacity: 0.9;
}

.datagrand-idp-document-audit-image {
  width: 100%;
  max-width: 1200px;
  height: 524px;
  margin: 0 auto;
  display: flex;
  justify-content: center;
  align-items: center;
}

.datagrand-idp-document-audit-image img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .datagrand-idp-document-audit {
    padding: 60px 0;
  }

  .datagrand-idp-document-audit-content {
    padding: 0 40px;
  }

  .datagrand-idp-document-audit-title {
    font-size: 24px;
  }

  .datagrand-idp-document-audit-image {
    width: 100%;
    height: auto;
    max-height: 524px;
  }

  .datagrand-idp-document-audit-image img {
    width: 100%;
    height: auto;
  }
}

/* 表格识别提取区域 */
.datagrand-idp-table-recognition {
  background: url(/images/products/idp/idp-6-1.png) no-repeat center center;
  background-size: cover;
  padding: 80px 0;
  color: #252b3a;
}

.datagrand-idp-table-recognition-content {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 80px;
  text-align: center;
}

.datagrand-idp-table-recognition-title {
  font-size: 30px;
  font-weight: 500;
  margin-bottom: 24px;
  line-height: 1.2;
}

.datagrand-idp-table-recognition-desc {
  font-size: 16px;
  line-height: 1.5;
  margin-bottom: 48px;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
}

.datagrand-idp-table-recognition-image {
  width: 100%;
  max-width: 1200px;
  height: 524px;
  margin: 0 auto;
  display: flex;
  justify-content: center;
  align-items: center;
}

.datagrand-idp-table-recognition-image img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .datagrand-idp-table-recognition {
    padding: 60px 0;
  }

  .datagrand-idp-table-recognition-content {
    padding: 0 40px;
  }

  .datagrand-idp-table-recognition-title {
    font-size: 24px;
  }

  .datagrand-idp-table-recognition-image {
    width: 100%;
    height: auto;
    max-height: 524px;
  }

  .datagrand-idp-table-recognition-image img {
    width: 100%;
    height: auto;
  }
}

/* 智能合同管理区域 */
.datagrand-idp-contract-management {
  background: url(/images/products/idp/idp-7-1.png) no-repeat center center;
  background-size: cover;
  padding: 80px 0;
  color: #fff;
}

.datagrand-idp-contract-management-content {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 80px;
  text-align: center;
}

.datagrand-idp-contract-management-title {
  font-size: 30px;
  font-weight: 500;
  margin-bottom: 24px;
  line-height: 1.2;
}

.datagrand-idp-contract-management-desc {
  font-size: 16px;
  line-height: 1.5;
  margin-bottom: 48px;
  max-width: 800px;
  margin-left: auto;
  margin-right: auto;
  opacity: 0.9;
}

.datagrand-idp-contract-management-image-container {
  position: relative;
  width: 100%;
  max-width: 1200px;
  height: 524px;
  margin: 0 auto;
  display: flex;
  justify-content: center;
  align-items: center;
}

.datagrand-idp-contract-management-button {
  position: absolute;
  bottom: -18px;
  right: 0;
  display: flex;
  justify-content: center;
  align-items: center;
}

.datagrand-idp-contract-management-btn {
  background-color: #1890ff;
  color: #fff;
  border: none;
  padding: 12px 24px;
  font-size: 16px;
  font-weight: 500;
  border-radius: 4px;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

.datagrand-idp-contract-management-btn:hover {
  background-color: #40a9ff;
}

.datagrand-idp-contract-management-image {
  width: 100%;
  height: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
}

.datagrand-idp-contract-management-image img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .datagrand-idp-contract-management {
    padding: 60px 0;
  }

  .datagrand-idp-contract-management-content {
    padding: 0 40px;
  }

  .datagrand-idp-contract-management-title {
    font-size: 24px;
  }

  .datagrand-idp-contract-management-image-container {
    height: auto;
    max-height: 524px;
  }

  .datagrand-idp-contract-management-button {
    position: absolute;
    bottom: 0;
    right: 0;
    margin-bottom: 10px;
    margin-right: 10px;
  }

  .datagrand-idp-contract-management-image {
    height: auto;
    max-height: 524px;
  }

  .datagrand-idp-contract-management-image img {
    width: 100%;
    height: auto;
  }
}
/* 动画效果 */
.animate-on-scroll {
  opacity: 0;
  transform: translateY(30px);
  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
}

.animate-on-scroll.animate-in {
  opacity: 1;
  transform: translateY(0);
}

/* 图片动画 */
.animate-on-scroll img {
  opacity: 0;
  transform: scale(0.9);
  transition: opacity 0.6s ease-out, transform 0.6s ease-out;
  transition-delay: 0.2s;
}

.animate-on-scroll.animate-in img {
  opacity: 1;
  transform: scale(1);
}
</style>