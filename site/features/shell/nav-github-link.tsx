"use client";

import type { UiStrings } from "../../app-types";
import { getGithubRepoUrl } from "../../site-config.ts";

export interface NavGithubLinkProps {
  readonly strings: Pick<UiStrings, "navGithubAria" | "navOpenSource">;
}

/** 顶栏的开源仓库入口，只做跳转，不请求 GitHub 接口、不展示统计数字。 */
export function NavGithubLink({ strings }: NavGithubLinkProps) {
  return (
    <a
      className="nav-github"
      href={getGithubRepoUrl()}
      target="_blank"
      rel="noopener noreferrer"
      aria-label={strings.navGithubAria}
      title={strings.navGithubAria}
    >
      <i className="ti ti-brand-github" aria-hidden="true" />
      <span className="nav-github-label">{strings.navOpenSource}</span>
    </a>
  );
}
