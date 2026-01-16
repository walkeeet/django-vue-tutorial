<template>
  <div class="article-toc">
    <h3>文章目录</h3>
    <nav class="toc-nav">
      <ul class="toc-list">
        <li v-for="item in tocData" :key="item.id" class="toc-item level-2">
          <a :href="'#' + item.id" @click="handleClick" :class="{ active: activeId === item.id }">{{ item.title }}</a>
          <ul v-if="item.children && item.children.length > 0" class="toc-list">
            <li v-for="child in item.children" :key="child.id" class="toc-item level-3">
              <a :href="'#' + child.id" @click="handleClick" :class="{ active: activeId === child.id }">{{ child.title }}</a>
            </li>
          </ul>
        </li>
      </ul>
    </nav>
  </div>
</template>

<script>
export default {
  name: 'ArticleToc',
  props: {
    tocData: {
      type: Array,
      default: () => []
    }
  },
  data() {
    return {
      activeId: ''
    }
  },
  mounted() {
    window.addEventListener('scroll', this.handleScroll)
  },
  beforeDestroy() {
    window.removeEventListener('scroll', this.handleScroll)
  },
  methods: {
    handleClick(e) {
      e.preventDefault()
      const id = e.target.getAttribute('href').substring(1)
      const element = document.getElementById(id)
      if (element) {
        element.scrollIntoView({ behavior: 'smooth' })
        this.activeId = id
      }
    },
    handleScroll() {
      const headings = document.querySelectorAll('h2, h3')
      let currentActiveId = ''
      
      headings.forEach(heading => {
        const rect = heading.getBoundingClientRect()
        if (rect.top <= 100) {
          currentActiveId = heading.id
        }
      })
      
      if (currentActiveId) {
        this.activeId = currentActiveId
      }
    }
  }
}
</script>

<style scoped>
.article-toc {
  position: sticky;
  top: 20px;
  padding: 20px;
  background: #f9f9f9;
  border-radius: 8px;
  max-height: calc(100vh - 40px);
  overflow-y: auto;
}

.article-toc h3 {
  margin-top: 0;
  margin-bottom: 15px;
  font-size: 1.2rem;
  color: #333;
}

.toc-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.toc-item {
  margin-bottom: 8px;
}

.toc-item.level-2 > a {
  font-weight: 600;
  color: #333;
}

.toc-item.level-3 {
  padding-left: 15px;
  margin-bottom: 6px;
}

.toc-item.level-3 > a {
  font-size: 0.9rem;
  color: #666;
}

.toc-item a {
  text-decoration: none;
  color: #666;
  transition: color 0.2s;
}

.toc-item a:hover {
  color: #007bff;
}

.toc-item a.active {
  color: #007bff;
  font-weight: 600;
}
</style>