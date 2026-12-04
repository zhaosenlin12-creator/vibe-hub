"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { withBasePath } from "../../routes.ts";

/* Resolve through the mount path so a deploy that ships only /vibe/ still has
   both the thumbnail and the enlarged code. */
const QR_THUMB_SRC = withBasePath("/assets/community/douyin-group-qr.png");
const QR_LARGE_SRC = withBasePath("/assets/community/douyin-group-qr-large.png");

export interface CommunityQrProps {
  readonly isEn: boolean;
}

/**
 * 学习交流群二维码。缩略图可点击放大，方便用手机扫码。
 */
export function CommunityQr({ isEn }: CommunityQrProps) {
  const [open, setOpen] = useState(false);
  const triggerRef = useRef<HTMLButtonElement | null>(null);
  const closeRef = useRef<HTMLButtonElement | null>(null);

  const close = useCallback(() => {
    setOpen(false);
  }, []);

  useEffect(() => {
    if (!open) return;

    const trigger = triggerRef.current;
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") close();
    };
    document.addEventListener("keydown", onKeyDown);

    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    closeRef.current?.focus();

    return () => {
      document.removeEventListener("keydown", onKeyDown);
      document.body.style.overflow = previousOverflow;
      trigger?.focus();
    };
  }, [open, close]);

  const enlargeLabel = isEn ? "Enlarge the study group QR code" : "放大查看学习交流群二维码";
  const closeLabel = isEn ? "Close" : "关闭";
  const groupLabel = isEn ? "Study group" : "学习交流群";
  const scanLabel = isEn ? "Scan in Douyin" : "抖音扫码加入";

  const lightbox =
    open && typeof document !== "undefined"
      ? createPortal(
          <div className="qr-lightbox" role="dialog" aria-modal="true" aria-label={enlargeLabel}>
            <button
              type="button"
              className="qr-lightbox-mask"
              onClick={close}
              tabIndex={-1}
              aria-hidden="true"
            />
            <div className="qr-lightbox-panel">
              <button
                type="button"
                className="qr-lightbox-close"
                onClick={close}
                ref={closeRef}
                aria-label={closeLabel}
                title={closeLabel}
              >
                <i className="ti ti-x" aria-hidden="true" />
              </button>
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img
                className="qr-lightbox-image"
                src={QR_LARGE_SRC}
                alt={isEn ? "VibeHub study group QR code" : "VibeHub 学习交流群二维码"}
                width="396"
                height="396"
              />
              <p className="qr-lightbox-caption">
                <strong>{groupLabel}</strong>
                <span>{scanLabel}</span>
              </p>
            </div>
          </div>,
          document.body,
        )
      : null;

  return (
    <>
      <button
        type="button"
        className="footer-group-qr"
        onClick={() => setOpen(true)}
        ref={triggerRef}
        aria-label={enlargeLabel}
        title={enlargeLabel}
      >
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img
          src={QR_THUMB_SRC}
          alt={isEn ? "VibeHub study group QR code" : "VibeHub 学习交流群二维码"}
          width="132"
          height="132"
          loading="lazy"
        />
        <span className="footer-group-qr-badge" aria-hidden="true">
          <i className="ti ti-maximize" />
        </span>
      </button>
      {lightbox}
    </>
  );
}
