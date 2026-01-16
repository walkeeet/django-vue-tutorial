<template>
    <div class="toc-container">
        <h3>目录</h3>
        <div class="toc-content">
            <ul v-if="tocData.length > 0" class="toc-list">
                <li v-for="(item, index) in tocData" :key="index" class="toc-item">
                    <a 
                        :href="'#' + item.anchor" 
                        :class="{'active': activeAnchor === item.anchor}"
                        @click.prevent="scrollToAnchor(item.anchor)"
                        class="toc-link toc-link-h2"
                    >
                        {{ item.title }}
                    </a>
                    <ul v-if="item.children && item.children.length > 0" class="toc-sublist">
                        <li v-for="(child, childIndex) in item.children" :key="childIndex" class="toc-subitem">
                            <a 
                                :href="'#' + child.anchor" 
                                :class="{'active': activeAnchor === child.anchor}"
                                @click.prevent="scrollToAnchor(child.anchor)"
                                class="toc-link toc-link-h3"
                            >
                                {{ child.title }}
                            </a>
                        </li>
                    </ul>
                </li>
            </ul>
            <p v-else class="toc-empty">暂无目录</p>
        </div>
    </div>
</template>

<script>
export default {
    name: 'TableOfContents',
    props: {
        tocData: {
            type: Array,
            default: () => []
        }
    },
    data() {
        return {
            activeAnchor: '',
            observer: null,
            headingElements: []
        }
    },
    mounted() {
        this.$nextTick(() => {
            this.initObserver()
            this.handleScroll()
            window.addEventListener('scroll', this.handleScroll)
        })
    },
    beforeUnmount() {
        if (this.observer) {
            this.observer.disconnect()
        }
        window.removeEventListener('scroll', this.handleScroll)
    },
    methods: {
        scrollToAnchor(anchor) {
            const element = document.getElementById(anchor)
            if (element) {
                const offset = 80
                const elementPosition = element.getBoundingClientRect().top
                const offsetPosition = elementPosition + window.pageYOffset - offset
                
                window.scrollTo({
                    top: offsetPosition,
                    behavior: 'smooth'
                })
            }
        },
        initObserver() {
            const options = {
                root: null,
                rootMargin: '-100px 0px -70% 0px',
                threshold: 0
            }
            
            this.observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        const id = entry.target.id
                        if (id) {
                            this.activeAnchor = id
                        }
                    }
                })
            }, options)
            
            this.observeHeadings()
        },
        observeHeadings() {
            const headings = document.querySelectorAll('.article-body h2, .article-body h3')
            headings.forEach(heading => {
                if (heading.id) {
                    this.observer.observe(heading)
                }
            })
        },
        handleScroll() {
            const headings = document.querySelectorAll('.article-body h2, .article-body h3')
            if (headings.length === 0) return
            
            const scrollPosition = window.scrollY + 100
            let currentAnchor = ''
            
            headings.forEach(heading => {
                const headingTop = heading.offsetTop
                if (scrollPosition >= headingTop) {
                    currentAnchor = heading.id
                }
            })
            
            if (currentAnchor) {
                this.activeAnchor = currentAnchor
            }
        }
    }
}
</script>

<style scoped>
.toc-container {
    position: sticky;
    top: 20px;
    max-height: calc(100vh - 40px);
    overflow-y: auto;
}

.toc-container h3 {
    margin: 0 0 15px 0;
    font-size: 18px;
    font-weight: 600;
    color: #333;
    border-bottom: 2px solid #e0e0e0;
    padding-bottom: 10px;
}

.toc-content {
    background: #f9f9f9;
    border-radius: 8px;
    padding: 15px;
}

.toc-list {
    list-style: none;
    padding: 0;
    margin: 0;
}

.toc-item {
    margin-bottom: 8px;
}

.toc-sublist {
    list-style: none;
    padding-left: 20px;
    margin: 5px 0 0 0;
}

.toc-subitem {
    margin-bottom: 5px;
}

.toc-link {
    display: block;
    color: #666;
    text-decoration: none;
    padding: 5px 8px;
    border-radius: 4px;
    transition: all 0.3s ease;
    font-size: 14px;
}

.toc-link:hover {
    background: #e8f4fd;
    color: #1976d2;
}

.toc-link.active {
    background: #1976d2;
    color: white;
    font-weight: 500;
}

.toc-link-h2 {
    font-weight: 500;
    font-size: 15px;
}

.toc-link-h3 {
    font-size: 13px;
}

.toc-empty {
    color: #999;
    text-align: center;
    padding: 20px 0;
    font-size: 14px;
}

.toc-container::-webkit-scrollbar {
    width: 6px;
}

.toc-container::-webkit-scrollbar-track {
    background: #f1f1f1;
    border-radius: 3px;
}

.toc-container::-webkit-scrollbar-thumb {
    background: #ccc;
    border-radius: 3px;
}

.toc-container::-webkit-scrollbar-thumb:hover {
    background: #999;
}
</style>
