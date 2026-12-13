(() => {
  "use strict";

  const entryList = document.querySelector("#entry-list");
  const catalog = entryList?.closest(".catalog");

  if (!entryList || !catalog || catalog.querySelector(".catalog-foot")) {
    return;
  }

  entryList.tabIndex = 0;
  entryList.setAttribute(
    "aria-label",
    "广州话语料列表，可在目录内上下滚动查看全部 53 条"
  );

  const catalogFoot = document.createElement("div");
  catalogFoot.className = "catalog-foot";
  catalogFoot.innerHTML = `
    <span>目录内上下滚动，查看全部 53 条语料</span>
    <a href="#atlas">下个模块：文化图集 <span aria-hidden="true">↓</span></a>
  `;
  catalog.append(catalogFoot);
})();
