<template>
  <div id="app">
    <a-layout style="min-height: 100vh">
      <a-layout-header class="app-header">
        <div class="logo-container">
          <span class="logo-emoji">🌍</span>
          <span class="logo-text gradient-text">智能旅行助手</span>
          <span class="logo-subtext">AI Travel Agent</span>
        </div>
      </a-layout-header>
      
      <a-layout-content class="app-content">
        <router-view />
      </a-layout-content>
      
      <a-layout-footer class="app-footer">
        智能旅行助手 ©2026 • Powered by HelloAgents Framework
      </a-layout-footer>
    </a-layout>
  </div>
</template>

<script setup lang="ts">
</script>

<style scoped>
.app-header {
  height: 70px;
  display: flex;
  align-items: center;
  padding: 0 40px;
  background: rgba(10, 11, 16, 0.6) !important;
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.06);
  position: sticky;
  top: 0;
  z-index: 100;
}

.logo-container {
  display: flex;
  align-items: center;
  gap: 12px;
}

.logo-emoji {
  font-size: 28px;
  filter: drop-shadow(0 0 10px rgba(99, 102, 241, 0.4));
}

.logo-text {
  font-size: 24px;
  font-weight: 800;
  letter-spacing: 1px;
}

.logo-subtext {
  font-size: 12px;
  color: rgba(255, 255, 255, 0.35);
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 2px;
  margin-left: 8px;
  border-left: 1px solid rgba(255, 255, 255, 0.15);
  padding-left: 12px;
  height: 14px;
  display: flex;
  align-items: center;
}

.app-content {
  padding: 40px 24px;
  position: relative;
  z-index: 1;
}

.app-footer {
  text-align: center;
  font-size: 13px;
  letter-spacing: 0.5px;
}
</style>

