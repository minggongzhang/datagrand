<template>
  <section class="datagrand-knowledge-more">
    <div class="datagrand-container">
      <h2 class="datagrand-knowledge-more-title">{{ title }}</h2>
      <div class="datagrand-knowledge-more-items">
        <div
          v-for="(item, index) in items"
          :key="index"
          class="datagrand-knowledge-more-item"
        >
          <div class="datagrand-knowledge-more-item-image">
            <img :src="item.image" :alt="item.title" />
          </div>
          <h3 class="datagrand-knowledge-more-item-title">{{ item.title }}</h3>
          <p class="datagrand-knowledge-more-item-desc">
            {{ item.description }}
          </p>
          <a href="#" class="datagrand-knowledge-more-item-link"
            >点击查看文章 →</a
          >
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
defineProps({
  title: {
    type: String,
    default: "了解更多",
  },
  items: {
    type: Array,
    default: () => [],
  },
});
</script>

<style scoped>
/* 了解更多区域样式 */
.datagrand-knowledge-more {
  padding: 60px 0;
  text-align: center;
  background-color: #f2f6ff;
  color: #333;
}

.datagrand-knowledge-more-title {
  font-size: 28px;
  font-weight: 500;
  margin-bottom: 40px;
  color: #333;
}

.datagrand-knowledge-more-items {
  display: flex;
  justify-content: center;
  gap: 30px;
  flex-wrap: wrap;
}

.datagrand-knowledge-more-item {
  flex: 1;
  max-width: 380px;
  background-color: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  padding: 20px;
  text-align: left;
}

.datagrand-knowledge-more-item-image {
  height: 168px;
  margin-bottom: 20px;
  overflow: hidden;
  border-radius: 4px;
}

.datagrand-knowledge-more-item-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.datagrand-knowledge-more-item-title {
  font-size: 18px;
  font-weight: 500;
  margin-bottom: 15px;
  color: #333;
  line-height: 1.4;
}

.datagrand-knowledge-more-item-desc {
  font-size: 14px;
  color: #666;
  line-height: 1.6;
  margin-bottom: 20px;
  height: 120px;
  overflow: hidden;
  display: -webkit-box;
  -webkit-line-clamp: 4;
  -webkit-box-orient: vertical;
}

.datagrand-knowledge-more-item-link {
  font-size: 14px;
  color: #1890ff;
  text-decoration: none;
  display: inline-block;
  margin-top: 10px;
  transition: color 0.3s;
}

.datagrand-knowledge-more-item-link:hover {
  color: #40a9ff;
  text-decoration: underline;
}

@media (max-width: 1200px) {
  .datagrand-knowledge-more-items {
    flex-direction: column;
    align-items: center;
  }

  .datagrand-knowledge-more-item {
    max-width: 100%;
  }
}

@media (max-width: 768px) {
  .datagrand-knowledge-more {
    padding: 40px 0;
  }

  .datagrand-knowledge-more-title {
    font-size: 24px;
  }

  .datagrand-knowledge-more-item-title {
    font-size: 16px;
  }

  .datagrand-knowledge-more-item-desc {
    font-size: 12px;
  }
}
</style>