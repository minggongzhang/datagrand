<template>
  <header class="datagrand-header">
    <div class="datagrand-nav">
      <router-link to="/" class="datagrand-logo-link">
        <img
          src="/images/logo/dg-logo-v2.png"
          class="datagrand-logo"
          alt="达观数据"
        />
      </router-link>
      <el-menu
        :default-active="activeIndex"
        mode="horizontal"
        class="datagrand-nav-menu"
      >
        <el-dropdown
          trigger="hover"
          placement="bottom"
          popper-class="datagrand-dropdown"
        >
          <span class="datagrand-dropdown-title">产品服务</span>
          <template #dropdown>
            <div
              class="datagrand-dropdown-content datagrand-dropdown-content-products"
            >
              <router-link to="/products/agent" class="datagrand-dropdown-item"
                >AI Agent智能体平台</router-link
              >
              <router-link to="/products/rpa" class="datagrand-dropdown-item"
                >机器人流程自动化（RPA）</router-link
              >
              <router-link to="/products/kms" class="datagrand-dropdown-item"
                >智能知识管理系统（KMS）</router-link
              >
              <router-link to="/products/large-model" class="datagrand-dropdown-item"
                >垂直大模型与智能问答</router-link
              >
              <router-link to="/products/idp" class="datagrand-dropdown-item"
                >智能文档处理平台（IDP）</router-link
              >
              <router-link to="/products/ocr" class="datagrand-dropdown-item"
                >智能图像识别平台（OCR）</router-link
              >
              <router-link to="/products/recommend" class="datagrand-dropdown-item"
                >智能推荐营销平台</router-link
              >
            </div>
          </template>
        </el-dropdown>
        <el-dropdown
          trigger="hover"
          placement="bottom"
          popper-class="datagrand-dropdown"
        >
          <span class="datagrand-dropdown-title">解决方案</span>
          <template #dropdown>
            <div
              class="datagrand-dropdown-content datagrand-dropdown-content-solutions"
            >
              <div class="datagrand-dropdown-column">
                <h4 class="datagrand-dropdown-column-title">
                  智能银行解决方案
                </h4>
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >银行智能体（Agent）</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >银行知识库和问答</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >银行智能推荐</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >信贷文档审阅</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >信贷流水核查</a
                >
              </div>
              <div class="datagrand-dropdown-column">
                <h4 class="datagrand-dropdown-column-title">
                  智能证券解决方案
                </h4>
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >证券智能体（Agent）</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >投行文档质控</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >财务报表核查</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >上市流水核查</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >智能研报审核</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >基金合同审阅</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >智能函证处理</a
                >
              </div>
              <div class="datagrand-dropdown-column">
                <h4 class="datagrand-dropdown-column-title">
                  工业制造解决方案
                </h4>
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >工业知识管理</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >供应链智能体（Agent）</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >企业运营智能体（Agent）</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >电力能源智能体（Agent）</a
                >
                <a href="#" target="_blank" class="datagrand-dropdown-item"
                  >财务审阅智能体（Agent）</a
                >
              </div>
            </div>
          </template>
        </el-dropdown>
        <el-menu-item index="cases">
          <a href="#" target="_blank">客户案例</a>
        </el-menu-item>
        <el-menu-item index="news">
          <a href="#" target="_blank">新闻动态</a>
        </el-menu-item>
        <el-menu-item index="about">
          <a href="#" target="_blank">关于我们</a>
        </el-menu-item>
        <el-menu-item index="contact">
          <img
            src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADYAAAA2CAYAAACMRWrdAAAACXBIWXMAABcRAAAXEQHKJvM/AAADOUlEQVRogd2a75WcIBTF7+bk+04JdrB2EEqYDmI62BIswVSwljAlmA6cDkwHbgU3H5CzzBMYUBzN3HPeGf8g8oMHPBhfSOIZ9W3vAmylpwX7npD2BOAMQAEorOs9gAbAkKtQWUTynp1INiRHhlVF5PUwu5fgHAFk67w3kLEX+kfFCsCH4/oVQAdghHbJn9a9v7h10/0UaCmpC8nSkfZdpDuES/r6lHS/e4UdRAUcEqxe0AKy1U5HBLNbK7b2iwWVsanJCfoM4NU6ryO76gA9qNj57CoJVlrHV+jJN1atdawWliebJJiyjlOgAD0FGL1i51YLxYpDYl499DxmpFILk1O5g+DOOlaZ805SbrCLdfyGHaOQEFixIL9RnKsFeWSRBOus4xJpKnHbYsAc9GGSYPZI+Aa9BotRCV0p9hz4G3PQx0nM2KcFEUTJeWzZ7h15uC72VgG7/xHKB1aJgrqWKsYuR4Qi57EioPvFp3X+HvDkVpynRivbyUPcJLSa7bojD7BkoccVwfkypAtkokTawy40jdWiwKGNGtnXdt/UCd2UWwQhNyscaUPuuysYOB8h20BauQHUBypidzBQ9y9bITdrjwIX2lc0KqCHcRMufUKHUIMnfQ8djhldoYPhUNxYTdZN+fZYO3VE1kCKm514OwWQenvO1+eku9vqqKeeKvD8Ylf0uVmov7ngSL1NFwvl0kg9Ale84+KpvisL29yBk/2TUx7KA+VKH1LjA0wFW7JLXEcW0s6nnM6bCNg+B5h5aSqc4u02eAgqlEdNt4vXOcBA958WMYWrHIAxz0krBOCQC8wUcgmcqZhLQvqYyr3pa2vA1sKtNbnaV/b9tdtvLYBf4toH5uu0xytT7blarqfuC1u1mHTFm/s5X6Q4Hy1HziflXNZZ7xm2BAPno5VRx7ytp0T+9dZg4NfnEy7VXB/tR60TtwAz5vuUYlwB6IpBna6+Jdi91iN1IK0i81KOiup86bcGM1YyHPONE2Q1AZjWLKZrrmeDi9hHgdm1HgKMVReC2gPMWEHtokMiUPT0EbM1sLVKfH1V98OT5g/0DnWLyL+mjgDmkpp+Byz8XPCoYKv1tF+YPi3YP38P5E5Om2B3AAAAAElFTkSuQmCC"
            style="width: 15px; height: 15px; margin-right: 5px"
          />
          <span>400-175-9889</span>
        </el-menu-item>
        <el-menu-item index="language" class="datagrand-hidden-xs">
          <div class="datagrand-national-btn">
            <a href="/#" target="_blank">En</a>
            <!---->
          </div>
        </el-menu-item>
        <el-menu-item index="free-trial" class="datagrand-hidden-xs">
          <el-button type="primary" class="datagrand-header-button"
            >免费试用</el-button
          >
        </el-menu-item>
      </el-menu>
    </div>
  </header>
</template>

<script setup>
import { ref } from 'vue';

const activeIndex = ref('home');
</script>

<style scoped>
/* 样式将在style.css中定义 */
</style>