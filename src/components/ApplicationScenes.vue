<template>
  <section class="datagrand-index-scene">
    <div class="datagrand-container">
      <h1 class="datagrand-index-title">应用场景</h1>
      <div class="datagrand-index-desc">达观数据已定制多种行业解决方案</div>
      <div class="datagrand-index-desc">助力企业快速实现智能化升级</div>

      <div class="datagrand-card-container">
        <div
          class="datagrand-card"
          v-for="(scene, index) in scenes"
          :key="index"
        >
          <div class="datagrand-card-title">
            <img :src="scene.image" :alt="scene.title" />
            <div
              class="datagrand-text-overlay"
              :class="'datagrand-text-overlay-' + index"
            >
              {{ scene.title }}
            </div>
          </div>
          <div class="datagrand-card-content">
            <p>{{ scene.description }}</p>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref } from 'vue';

// 应用场景数据
const scenes = ref([
  {
    title: "文档管理",
    image: "/images/index-scene-card-1.png",
    description:
      "要素提取 / 文档比对 / 文档审核\n版面分析 / 表格分析 / 风险审核\n表单识别 / 全文分析 / 复文档识别\n......",
  },
  {
    title: "写作分析",
    image: "/images/index-scene-card-2.png",
    description:
      "工作报告 / 商业计划书 / 电子邮件\n股权写作 / 尽调报告 / 发行上市\n债券写作 / 债券募集书 / 研报写作\n产品手册 / 合同写作 / 维修手册\n......",
  },
  {
    title: "智能问答搜索",
    image: "/images/index-scene-card-3.png",
    description:
      "制度问答 / 政策问答 / 客服问答\n手册问答 / 故障排查问答 / 招标问答\n搜索问答 / 图谱问答 / 数据库问答\n......",
  },
  {
    title: "数字员工",
    image: "/images/index-scene-card-4.png",
    description:
      "自动代填 / 数据录入 / 报表生成\n财务核对 / 订单处理 / 发票处理\n流程自动化 / 业务自动化 / 银行自动化\n......",
  },
  {
    title: "智能营销",
    image: "/images/index-scene-card-5.png",
    description:
      "商品推荐 / 资讯推荐 / 理财推荐\n内容推荐 / 视频推荐 / 小说推荐\n政务推荐 / 知识推荐 / 智能分类\n......",
  },
]);
</script>

<style scoped>
/* 样式将在style.css中定义 */
</style>