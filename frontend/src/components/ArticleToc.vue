<template>
  <div class="article-toc">
    <h3>文章目录</h3>
    <nav v-if="tocData.length > 0">
      <ul class="toc-list">
        <li 
          v-for="item in tocData" 
          :key="item.id"
          class="toc-item level-2"
          :class="{ active: activeId === item.id }"
        >
          <a 
            :href="'#' + item.id"
            @click="scrollToSection(item.id)"
          >
            {{ item.text }}
          </a>
          <ul v-if="item.children && item.children.length > 0" class="toc-list level-3">
            <li 
              v-for="child in item.children"
              :key="child.id"
              class="toc-item level-3"
              :class="{ active: activeId === child.id }"
            >
              <a 
                :href="'#' + child.id"
                @click="scrollToSection(child.id)"
              >
                {{ child.text }}
              </a>
            </li>
          </ul>
        </li>
      </ul>
    </nav>
    <p v-else class="no-toc">暂无目录</p>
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
      activeId: null,
      headings: []
    }
  },
  mounted() {
    this.initializeHeadings()
    window.addEventListener('scroll', this.handleScroll)
  },
  beforeDestroy() {
    window.removeEventListener('scroll', this.handleScroll)
  },
  methods: {
    initializeHeadings() {
      const allHeadings = []
      this.tocData.forEach(item => {
        allHeadings.push({ id: item.id, level: 2 })
        if (item.children) {
          item.children.forEach(child => {
            allHeadings.push({ id: child.id, level: 3 })
          })
        }
      })
      this.headings = allHeadings
    },
    handleScroll() {
      const scrollPosition = window.scrollY + 100
      
      for (let i = this.headings.length - 1; i >= 0; i--) {
        const heading = document.getElementById(this.headings[i].id)
        if (heading && heading.offsetTop <= scrollPosition) {
          this.activeId = this.headings[i].id
          break
        }
      }
      
      if (!this.activeId && this.headings.length > 0) {
        const firstHeading = document.getElementById(this.headings[0].id)
        if (firstHeading && firstHeading.offsetTop > scrollPosition) {
          this.activeId = this.headings[0].id
        }
      }
    },
    scrollToSection(id) {
      const element = document.getElementById(id)
      if (element) {
        element.scrollIntoView({ behavior: 'smooth' })
      }
    }
  }
}
</script>

<style scoped>
.article-toc {
  position: sticky;
  top: 20px;
  background: #f9f9f9;
  padding: 20px;
  border-radius: 8px;
  border: 1px solid #e0e0e0;
  max-height: calc(100vh - 40px);
  overflow-y: auto;
}

.article-toc h3 {
  margin-top: 0;
  margin-bottom: 15px;
  font-size: 18px;
  color: #333;
  border-bottom: 2px solid #007bff;
  padding-bottom: 10px;
}

.toc-list {
  list-style: none;
  padding-left: 0;
  margin: 0;
}

.toc-item {
  margin-bottom: 8px;
}

.toc-item a {
  color: #666;
  text-decoration: none;
  transition: color 0.3s ease;
  cursor: pointer;
}

.toc-item a:hover {
  color: #007bff;
}

.toc-item.active a {
  color: #007bff;
  font-weight: 600;
}

.toc-item.level-3 {
  padding-left: 20px;
  font-size: 0.9em;
}

.no-toc {
  color: #999;
  font-style: italic;
}
</style>
