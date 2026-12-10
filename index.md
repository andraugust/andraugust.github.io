---
layout: default
---

<figure class="home-quote">
  <blockquote>Figuring out the best way to explain something is almost always the best way to understand it yourself.</blockquote>
  <figcaption>&mdash; Leonard Susskind, <cite>The Theoretical Minimum</cite></figcaption>
</figure>

{% comment %}
  Any page whose front matter has a `thumb` is listed here: dated pages
  newest first, then undated ones (e.g. the songbook). Fields:
  title (or home_title), date, date_label, description, thumb, alt.
{% endcomment -%}
{% assign listed = site.pages | where_exp: "p", "p.thumb" -%}
{% assign dated = listed | where_exp: "p", "p.date" | sort: "date" | reverse -%}
{% assign undated = listed | where_exp: "p", "p.date == nil" -%}
{% assign posts = dated | concat: undated -%}

{% for post in posts -%}
{% assign href = post.url | remove_first: "/" -%}
{% assign name = post.home_title | default: post.title -%}
{% assign alt = name | append: " thumbnail" -%}
<div class="post-item">
  <a class="post-thumb" href="{{ href }}"><img src="{{ post.thumb }}" alt="{{ post.alt | default: alt }}"></a>
  <div>
    <h2><a href="{{ href }}">{{ name }}</a></h2>
    <p class="post-date">{{ post.date_label | default: post.date | date: "%m/%Y" }}</p>
    <p>{{ post.description }}</p>
  </div>
</div>
{% endfor %}
