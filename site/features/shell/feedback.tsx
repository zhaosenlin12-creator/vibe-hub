"use client";

import { useEffect, useState } from "react";
import type { Toast, ToastHostProps } from "../../app-types";
import { getGithubRepoUrl } from "../../site-config.ts";
import { CommunityQr } from "./community-qr.tsx";

export function ToastHost({ apiRef }: ToastHostProps) {
  const [toasts, setToasts] = useState<Toast[]>([]);

  useEffect(() => {
    apiRef.current = {
      show(text: string) {
        const id = Math.random().toString(36).slice(2);
        setToasts((items) => [...items, { id, text, leaving: false }]);
        window.setTimeout(() => {
          setToasts((items) =>
            items.map((item) => (item.id === id ? { ...item, leaving: true } : item)),
          );
        }, 2000);
        window.setTimeout(() => {
          setToasts((items) => items.filter((item) => item.id !== id));
        }, 2350);
      },
    };
    return () => {
      apiRef.current = null;
    };
  }, [apiRef]);

  return (
    <div id="toast-root">
      {toasts.map((toast) => (
        <div className={`toast${toast.leaving ? " leaving" : ""}`} key={toast.id}>
          <span className="t-dot"></span>
          {toast.text}
        </div>
      ))}
    </div>
  );
}

export interface SiteFooterProps {
  readonly isEn: boolean;
}

export function SiteFooter({ isEn }: SiteFooterProps) {
  const repoUrl = getGithubRepoUrl();
  return (
    <footer className="site-footer" id="contact">
      <div className="site-footer-shell">
        <div className="site-footer-content">
          <div className="footer-brand">
            <div className="footer-wordmark" aria-hidden="true">
              VibeHub
            </div>
            <p className="footer-tagline">
              {isEn
                ? "A visual glossary for learning AI-assisted coding."
                : "面向 AI 编程初学者的可视化术语学习站。"}
            </p>
            <a
              className="footer-repo-link"
              href={repoUrl}
              target="_blank"
              rel="noopener noreferrer"
            >
              <i className="ti ti-brand-github" aria-hidden="true" />
              <span>{isEn ? "Open source on GitHub" : "GitHub 开源仓库"}</span>
              <i className="ti ti-arrow-up-right" aria-hidden="true" />
            </a>
          </div>
          <figure className="footer-group">
            <CommunityQr isEn={isEn} />
            <figcaption>
              <strong>{isEn ? "Study group" : "学习交流群"}</strong>
              <span>{isEn ? "Scan in Douyin" : "抖音扫码加入"}</span>
            </figcaption>
          </figure>
        </div>
      </div>
    </footer>
  );
}
