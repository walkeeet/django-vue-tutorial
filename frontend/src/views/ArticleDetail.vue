<template>

    <BlogHeader/>

    <div v-if="article !== null" class="grid-container">
        <div>
            <h1 id="title">{{ article.title }}</h1>
            <p id="subtitle">
                本文由 {{ article.author.username }} 发布于 {{ formatted_time(article.created) }}
                <span v-if="isSuperuser">
                    <router-link :to="{ name: 'ArticleEdit', params: { id: article.id }}">更新与删除</router-link>
                </span>
            </p>
            <div v-html="processedBodyHtml" class="article-body"></div>
        </div>
        <div>
            <TableOfContents :tocData="article.toc_data || []" />
        </div>
    </div>

    <Comments :article="article" />

    <BlogFooter/>

</template>

<script>
    import BlogHeader from '@/components/BlogHeader.vue'
    import BlogFooter from '@/components/BlogFooter.vue'
    import Comments from '@/components/Comments.vue'
    import TableOfContents from '@/components/TableOfContents.vue'

    import axios from 'axios';


    export default {
        name: 'ArticleDetail',
        components: {BlogHeader, BlogFooter, Comments, TableOfContents},
        data: function () {
            return {
                article: null
            }
        },
        mounted() {
            axios
                .get('/api/article/' + this.$route.params.id)
                .then(response => (this.article = response.data))
        },
        methods: {
            formatted_time: function (iso_date_string) {
                const date = new Date(iso_date_string);
                return date.toLocaleDateString()
            },
            processBodyHtml(html) {
                if (!html) return ''
                
                let processedHtml = html
                const tocData = this.article?.toc_data || []
                
                tocData.forEach(item => {
                    const h2Regex = new RegExp(`<h2>${this.escapeRegExp(item.title)}</h2>`, 'g')
                    processedHtml = processedHtml.replace(h2Regex, `<h2 id="${item.anchor}">${item.title}</h2>`)
                    
                    if (item.children && item.children.length > 0) {
                        item.children.forEach(child => {
                            const h3Regex = new RegExp(`<h3>${this.escapeRegExp(child.title)}</h3>`, 'g')
                            processedHtml = processedHtml.replace(h3Regex, `<h3 id="${child.anchor}">${child.title}</h3>`)
                        })
                    }
                })
                
                return processedHtml
            },
            escapeRegExp(string) {
                return string.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
            }
        },
        computed: {
            isSuperuser() {
                return localStorage.getItem('isSuperuser.myblog') === 'true'
            },
            processedBodyHtml() {
                if (!this.article || !this.article.body_html) return ''
                return this.processBodyHtml(this.article.body_html)
            }
        }
    }
</script>

<style scoped>
    .grid-container {
        display: grid;
        grid-template-columns: 3fr 1fr;
        gap: 30px;
    }


    #title {
        text-align: center;
        font-size: x-large;
    }

    #subtitle {
        text-align: center;
        color: gray;
        font-size: small;
    }

</style>

<style>
    .article-body p img {
        max-width: 100%;
        border-radius: 50px;
        box-shadow: gray 0 0 20px;
    }

    .article-body h2 {
        margin-top: 30px;
        margin-bottom: 15px;
        font-size: 24px;
        font-weight: 600;
        color: #333;
        padding-bottom: 8px;
        border-bottom: 2px solid #e0e0e0;
    }

    .article-body h3 {
        margin-top: 25px;
        margin-bottom: 12px;
        font-size: 20px;
        font-weight: 500;
        color: #444;
    }

    .article-body p {
        line-height: 1.8;
        margin-bottom: 15px;
        color: #555;
    }

    .article-body pre {
        background: #f5f5f5;
        padding: 15px;
        border-radius: 5px;
        overflow-x: auto;
        margin: 15px 0;
    }

    .article-body code {
        background: #f5f5f5;
        padding: 2px 6px;
        border-radius: 3px;
        font-family: 'Courier New', monospace;
    }

    .article-body pre code {
        background: none;
        padding: 0;
    }
</style>