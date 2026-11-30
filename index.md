---
layout: default
---

<figure class="home-quote">
  <blockquote>Figuring out the best way to explain something is almost always the best way to understand it yourself.</blockquote>
  <figcaption>&mdash; Leonard Susskind, <cite>The Theoretical Minimum</cite></figcaption>
</figure>

{% for post in site.data.posts -%}
<div class="post-item">
  <a class="post-thumb" href="{{ post.page }}.html"><img src="{{ post.thumb }}" alt="{{ post.alt }}"></a>
  <div>
    <h2><a href="{{ post.page }}.html">{{ post.title }}</a></h2>
    <p class="post-date">{{ post.date }}</p>
    <p>{{ post.blurb }}</p>
  </div>
</div>
{% endfor %}
