---
layout: default
title: Ilana Yousuf
page_class: home
---
<section class="intro-hero" aria-labelledby="intro-title">
  <div class="intro-text">
    <h1 id="intro-title">{{ site.name | escape }}</h1>
    <p class="lede">{{ site.data.profile.subtitle | escape }}</p>
    <div class="hero-links">
      <a href="{{ '/projects/' | relative_url }}">See my work</a>
      <a href="{{ '/cv/' | relative_url }}">Read my CV</a>
    </div>
  </div>
  <img class="profile-image" src="{{ site.data.profile.portrait | relative_url }}" alt="Portrait of Ilana Yousuf" width="160" height="160">
</section>
<section class="home-work" id="projects" aria-labelledby="projects-title">
  <h2 class="section-label" id="projects-title">Selected work</h2>
  {% include project-grid.html %}
  <p class="more-link"><a href="{{ '/projects/' | relative_url }}">See all projects &rarr;</a></p>
</section>
<section class="home-about" id="about" aria-labelledby="about-title">
  <h2 class="section-label" id="about-title">About me</h2>
  <p>{{ site.data.profile.introduction | escape }}</p>
</section>
