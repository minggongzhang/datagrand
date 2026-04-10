<template>
  <section class="datagrand-index-product">
    <div class="datagrand-container">
      <h1 class="datagrand-index-title">
        领先的文本处理技术和智能知识管理服务
      </h1>
      <div class="datagrand-index-desc">
        您所需要的人工智能企业服务，达观数据以业界领先的水平为您提供
      </div>

      <div class="datagrand-product-showcase">
        <!-- 第一行产品图标 -->
        <div
          class="datagrand-product-row"
          @mouseleave="handleFirstRowMouseLeave"
        >
          <div class="datagrand-product-icons-grid first-row">
            <div
              class="datagrand-product-icon-item"
              v-for="(product, index) in firstRowProducts"
              :key="index"
              @mouseenter="
                hoveredFirstRowProduct = product.id;
                $nextTick(updateFirstRowPanelHeight);
              "
            >
              <div class="datagrand-icon-wrapper">
                <img :src="product.icon" :alt="product.title" />
              </div>
              <span class="datagrand-icon-title">{{ product.shortTitle }}</span>
            </div>
          </div>

          <!-- 第一行浮动详情容器（占满整行，会挤下第二行） -->
          <div
            class="datagrand-detail-panel"
            :style="firstRowPanelStyle"
            ref="firstRowPanelRef"
          >
            <div class="datagrand-panel-inner" v-if="hoveredFirstRowProduct">
              <div class="datagrand-panel-icon">
                <img
                  :src="currentFirstRowProduct.icon"
                  :alt="currentFirstRowProduct.title"
                />
              </div>
              <div class="datagrand-panel-content-text">
                <div class="datagrand-panel-title">
                  {{ currentFirstRowProduct.title }}
                </div>
                <div class="datagrand-panel-desc">
                  <span>{{ currentFirstRowProduct.description }}</span>
                  <div class="datagrand-panel-tags">
                    <span
                      class="datagrand-panel-tag"
                      v-for="(
                        feature, index
                      ) in currentFirstRowProduct.features"
                      :key="index"
                    >
                      {{ feature.title }}
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 第二行产品图标 -->
        <div
          class="datagrand-product-row"
          @mouseleave="handleSecondRowMouseLeave"
        >
          <div class="datagrand-product-icons-grid second-row">
            <div
              class="datagrand-product-icon-item"
              v-for="(product, index) in secondRowProducts"
              :key="index"
              @mouseenter="
                hoveredSecondRowProduct = product.id;
                $nextTick(updateSecondRowPanelHeight);
              "
            >
              <div class="datagrand-icon-wrapper">
                <img :src="product.icon" :alt="product.title" />
              </div>
              <span class="datagrand-icon-title">{{ product.shortTitle }}</span>
            </div>
          </div>

          <!-- 第二行浮动详情容器（占满整行，显示在第二行下方） -->
          <div
            class="datagrand-detail-panel"
            :style="secondRowPanelStyle"
            ref="secondRowPanelRef"
          >
            <div class="datagrand-panel-inner" v-if="hoveredSecondRowProduct">
              <div class="datagrand-panel-icon">
                <img
                  :src="currentSecondRowProduct.icon"
                  :alt="currentSecondRowProduct.title"
                />
              </div>
              <div class="datagrand-panel-content-text">
                <div class="datagrand-panel-title">
                  {{ currentSecondRowProduct.title }}
                </div>
                <div class="datagrand-panel-desc">
                  <span>{{ currentSecondRowProduct.description }}</span>
                  <div class="datagrand-panel-tags">
                    <span
                      class="datagrand-panel-tag"
                      v-for="(
                        feature, index
                      ) in currentSecondRowProduct.features"
                      :key="index"
                    >
                      {{ feature.title }}
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from "vue";

// 第一行当前悬停的产品ID
const hoveredFirstRowProduct = ref(null);
// 第二行当前悬停的产品ID
const hoveredSecondRowProduct = ref(null);

// 第一行面板高度
const firstRowPanelHeight = ref(0);
// 第二行面板高度
const secondRowPanelHeight = ref(0);

// 第一行面板引用
const firstRowPanelRef = ref(null);
// 第二行面板引用
const secondRowPanelRef = ref(null);

// 产品数据（添加id属性）
const products = ref([
  {
    id: "caozhi",
    icon: "/images/cz-logo-02.svg",
    shortTitle: "曹植大模型",
    title: "曹植大模型管理平台",
    description:
      "基于达观数据自研的垂直大模型，覆盖大模型训练、推理、应用全流程",
    link: "#czqa/",
    features: [
      {
        title: "曹植大模型一体机",
        desc: "私有化部署大模型应用，数据不出域",
      },
      {
        title: "曹植智能写作",
        desc: "基于大语言模型的智能写作助手，提供多种写作场景支持",
      },
    ],
  },
  {
    id: "idp",
    icon: "/images/idp-logo-02.svg",
    shortTitle: "智能文本处理 IDP",
    title: "智能文档处理平台",
    description:
      "采用自然语言处理技术、深度学习技术、计算机视觉等技术，打造全新的文档一体化处理系统",
    link: "#idps/",
    features: [
      {
        title: "文档智能审阅",
        desc: "自动抽取文档关键信息、对比文档差异、审核潜在风险",
      },
      {
        title: "表格识别分析",
        desc: "精准识别各类复杂表格，提取结构化数据",
      },
    ],
  },
  {
    id: "recommend",
    icon: "/images/product-logo-02.svg",
    shortTitle: "智能推荐平台",
    title: "智能推荐营销平台",
    description: "基于前沿的人工智能算法和大数据挖掘技术，进行智能地精准推荐",
    link: "#recommend/",
    features: [
      {
        title: "个性化推荐",
        desc: "基于用户画像和行为分析，提供精准推荐",
      },
      { title: "智能营销", desc: "全渠道营销自动化，提升转化率" },
    ],
  },
  {
    id: "kms",
    icon: "/images/kms-logo-02.svg",
    shortTitle: "智能知识管理 KMS",
    title: "智能知识管理系统",
    description:
      "基于知识图谱技术，构建企业知识管理体系，实现知识的积累、共享和创新",
    link: "#kms/",
    features: [
      {
        title: "知识图谱构建",
        desc: "自动构建企业知识图谱，实现知识关联",
      },
      { title: "智能搜索", desc: "基于语义的智能搜索，快速定位知识" },
    ],
  },
  {
    id: "rpa",
    icon: "/images/rpa-logo-02.svg",
    shortTitle: "智能 RPA 平台",
    title: "机器人流程自动化平台",
    description:
      "深度融合先进的自研人工智能技术，实现企业业务流程自动化和智能辅助",
    link: "#rpa/",
    features: [
      { title: "流程自动化", desc: "模拟人工操作，实现业务流程自动化" },
      { title: "智能辅助", desc: "AI驱动的智能决策辅助，提升工作效率" },
    ],
  },
  {
    id: "ocr",
    icon: "/images/ocr-logo-02.svg",
    shortTitle: "智能图像识别 OCR",
    title: "智能图像识别平台",
    description: "基于深度学习技术，提供高精度的文字识别和图像理解能力",
    link: "#ocr/",
    features: [
      {
        title: "文字识别",
        desc: "支持多种语言、多种场景的高精度OCR识别",
      },
      { title: "票据识别", desc: "自动识别各类票据、卡证信息" },
    ],
  },
  {
    id: "search",
    icon: "/images/search-logo-02.svg",
    shortTitle: "智能搜索平台",
    title: "智能搜索引擎",
    description: "基于自然语言处理技术，提供精准的语义搜索服务",
    link: "#search/",
    features: [
      { title: "语义理解", desc: "深度理解用户搜索意图，提供精准结果" },
      { title: "垂直搜索", desc: "针对特定领域的专业搜索解决方案" },
    ],
  },
  {
    id: "graph",
    icon: "/images/graph-logo-02.svg",
    shortTitle: "智能知识图谱",
    title: "知识图谱平台",
    description: "构建企业级知识图谱，实现知识的结构化管理和智能应用",
    link: "#graph/",
    features: [
      { title: "图谱构建", desc: "自动化知识抽取和图谱构建" },
      { title: "智能推理", desc: "基于图谱的智能推理和问答" },
    ],
  },
  {
    id: "xindai",
    icon: "/images/xindai-logo-02.svg",
    shortTitle: "信贷文档分析",
    title: "信贷文档智能分析",
    description: "针对信贷业务场景的智能文档处理解决方案",
    link: "#xindai/",
    features: [
      { title: "流水核查", desc: "自动识别和核查银行流水信息" },
      { title: "财报分析", desc: "智能分析财务报表，识别风险点" },
    ],
  },
  {
    id: "touhang",
    icon: "/images/touhang-logo-02.svg",
    shortTitle: "投行文档质控",
    title: "投行文档智能质控",
    description: "针对投行业务的智能文档审核和质量控制",
    link: "#touhang/",
    features: [
      { title: "文档审核", desc: "自动审核招股说明书等投行文档" },
      { title: "质控检查", desc: "智能检查文档质量和合规性" },
    ],
  },
]);

// 第一行产品（前5个）
const firstRowProducts = computed(() => products.value.slice(0, 5));

// 第二行产品（后5个）
const secondRowProducts = computed(() => products.value.slice(5));

// 第一行当前悬停的产品数据
const currentFirstRowProduct = computed(() => {
  if (!hoveredFirstRowProduct.value) return null;
  return (
    products.value.find((p) => p.id === hoveredFirstRowProduct.value) || null
  );
});

// 第二行当前悬停的产品数据
const currentSecondRowProduct = computed(() => {
  if (!hoveredSecondRowProduct.value) return null;
  return (
    products.value.find((p) => p.id === hoveredSecondRowProduct.value) || null
  );
});

// 第一行面板样式
const firstRowPanelStyle = computed(() => {
  return {
    height: hoveredFirstRowProduct.value
      ? firstRowPanelHeight.value + "px"
      : "0px",
    transition: "height 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94)",
    overflow: "hidden",
  };
});

// 第二行面板样式
const secondRowPanelStyle = computed(() => {
  return {
    height: hoveredSecondRowProduct.value
      ? secondRowPanelHeight.value + "px"
      : "0px",
    transition: "height 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94)",
    overflow: "hidden",
  };
});

// 更新第一行面板高度
const updateFirstRowPanelHeight = () => {
  if (firstRowPanelRef.value && hoveredFirstRowProduct.value) {
    // 强制浏览器重新计算布局
    firstRowPanelRef.value.style.height = "auto";
    firstRowPanelHeight.value = firstRowPanelRef.value.scrollHeight;
    // 恢复高度，触发动画
    firstRowPanelRef.value.style.height = firstRowPanelHeight.value + "px";
  } else {
    firstRowPanelHeight.value = 0;
  }
};

// 更新第二行面板高度
const updateSecondRowPanelHeight = () => {
  if (secondRowPanelRef.value && hoveredSecondRowProduct.value) {
    // 强制浏览器重新计算布局
    secondRowPanelRef.value.style.height = "auto";
    secondRowPanelHeight.value = secondRowPanelRef.value.scrollHeight;
    // 恢复高度，触发动画
    secondRowPanelRef.value.style.height = secondRowPanelHeight.value + "px";
  } else {
    secondRowPanelHeight.value = 0;
  }
};

// 处理第一行鼠标离开事件
const handleFirstRowMouseLeave = () => {
  hoveredFirstRowProduct.value = null;
  firstRowPanelHeight.value = 0;
};

// 处理第二行鼠标离开事件
const handleSecondRowMouseLeave = () => {
  hoveredSecondRowProduct.value = null;
  secondRowPanelHeight.value = 0;
};

// 生命周期钩子
onMounted(() => {
  // 监听窗口大小变化，更新面板高度
  window.addEventListener("resize", updateFirstRowPanelHeight);
  window.addEventListener("resize", updateSecondRowPanelHeight);
});

onBeforeUnmount(() => {
  window.removeEventListener("resize", updateFirstRowPanelHeight);
  window.removeEventListener("resize", updateSecondRowPanelHeight);
});
</script>

<style scoped>
/* 样式将在style.css中定义 */
</style>