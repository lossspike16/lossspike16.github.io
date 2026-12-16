```{=html}
<div class="post-list list">
<% for (const item of items) { %>
  <article class="post-entry" <%= metadataAttrs(item) %>>
    <div class="post-meta"><% if (item.date) { %><span class="listing-date"><%- item.date %></span><% } %><% if (item.categories && item.categories.length) { %><span class="post-categories listing-categories"><%- item.categories.join(' / ') %></span><% } %></div>
    <h3><a class="listing-title" href="<%- item.path %>"><%- item.title %></a></h3>
    <% if (item.description) { %><p class="post-description listing-description"><%- item.description %></p><% } %>
    <a class="post-read text-link" href="<%- item.path %>" aria-label="Read: <%- item.title %>">Read more <span aria-hidden="true">→</span></a>
  </article>
<% } %>
</div>
```
