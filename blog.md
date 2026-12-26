---
layout: page
title: Blog
seo_title: "Blog on molecular simulation and ML"
permalink: /blog/
description: "Explainers, short reviews, and project notes by Shihab Ahmed on molecular simulation, DFT, and machine-learned potentials."
image:
  path: /assets/social/blog.png
  width: 1200
  height: 630
---

Short reviews and project notes on topics close to my research, with references. Written for researchers and engineers coming from neighboring fields.

<ul class="posts">
{%- for post in site.posts %}
  <li><span class="date">{{ post.date | date: "%b %Y" }}</span><span><a href="{{ post.url | relative_url }}">{{ post.title }}</a><br><span class="desc">{{ post.description }}</span></span></li>
{%- endfor %}
</ul>
