---
layout: default
---

<link rel="stylesheet" type="text/css" media="all" href="quote.css" />

<figure class="quote" style="background-color: #212426;">
  <blockquote style="color: #a7a095;">
    Everything is interesting if you go into it deeply enough.
  </blockquote>
  <figcaption>
    &mdash; Richard Feynman, <cite>The Pleasure of Finding Things Out</cite>
  </figcaption>
</figure>

<div style="margin-bottom: 20px;"></div>

<figure class="quote" style="background-color: #212426;">
  <blockquote style="color: #a7a095;">
    Figuring out the best way to explain something is almost always the best way to understand it yourself.
  </blockquote>
  <figcaption>
    &mdash; Leonard Susskind, <cite>The Theoretical Minimum</cite>
  </figcaption>
</figure>

<div style="margin-bottom: 2.5em;"></div>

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
