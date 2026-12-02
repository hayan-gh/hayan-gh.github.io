#!/usr/bin/env python3
"""Optional text-only rebuild of the public CV.

The site serves cv/Hayan_Aljabr_CV_EN.pdf. That file is the master CV and is
what Download CV links to. This script is not part of the GitHub Pages build.

Running it with no arguments does not write anything. Pass --write to replace
the master PDF with a generated file built from the same facts. The generated
file omits the phone number.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "cv" / "Hayan_Aljabr_CV_EN.pdf"


def main():
    if "--write" not in sys.argv:
        print(
            f"Not writing. {OUT.relative_to(ROOT)} is the master CV served by the site. "
            "Pass --write to replace it with a generated, phone-free PDF."
        )
        return

    from fpdf import FPDF

    class CV(FPDF):
        def footer(self):
            self.set_y(-12)
            self.set_font("Inter", "", 8)
            self.set_text_color(90, 98, 108)
            self.cell(0, 6, f"Hayan Aljabr  ·  hayan.aljaber@gmail.com  ·  {self.page_no()}/{{nb}}", align="L")

    def block(pdf, height, text, font, size, style="", color=(27, 36, 48)):
        pdf.set_x(pdf.l_margin)
        pdf.set_font(font, style, size)
        pdf.set_text_color(*color)
        pdf.multi_cell(0, height, text, new_x="LMARGIN", new_y="NEXT")

    def heading(pdf, text):
        pdf.ln(3)
        block(pdf, 7, text, "Serif", 13, "B", (14, 95, 92))
        pdf.set_draw_color(221, 212, 196)
        y = pdf.get_y()
        pdf.line(16, y, 194, y)
        pdf.ln(3)

    def role(pdf, title, org, meta):
        block(pdf, 6, title, "Serif", 12, "B")
        block(pdf, 5.5, org, "Inter", 10.5, "B")
        if meta:
            block(pdf, 5, meta, "Inter", 9.5, "", (92, 101, 112))
        pdf.ln(1)

    def bullets(pdf, items):
        for item in items:
            pdf.set_font("Inter", "", 10)
            pdf.set_text_color(27, 36, 48)
            pdf.set_x(18)
            pdf.multi_cell(0, 4.8, "•  " + item, new_x="LMARGIN", new_y="NEXT")
            pdf.ln(1.1)

    pdf = CV(format="A4")
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.alias_nb_pages()
    pdf.add_font("Inter", "", str(FONTS / "Inter-Regular.ttf"))
    pdf.add_font("Inter", "B", str(FONTS / "Inter-SemiBold.ttf"))
    pdf.add_font("Serif", "B", str(FONTS / "NotoSerif-Bold.ttf"))
    pdf.add_page()
    block(pdf, 10, "Hayan Aljabr", "Serif", 22, "B")
    block(
        pdf,
        6,
        "Senior Backend Engineer | FinTech & Payments | Python · FastAPI · PostgreSQL | Odoo/ERP",
        "Inter",
        11,
        "B",
        (14, 95, 92),
    )
    pdf.ln(1)
    block(
        pdf,
        5,
        "Damascus, Syria   ·   hayan.aljaber@gmail.com\n"
        "linkedin.com/in/hayan-aljabr   ·   github.com/hayan-gh   ·   hayan-gh.github.io",
        "Inter",
        9.5,
        "",
        (92, 101, 112),
    )
    pdf.ln(2)
    block(
        pdf,
        5.2,
        "Backend engineer with about three years of experience building payment and banking "
        "systems in Python. Designs and owns services end to end: FastAPI and Flask APIs on "
        "PostgreSQL, an Apache Fineract ledger, and integrations with mobile operators and "
        "payment providers. Focuses on the parts that must not fail: idempotency, reconciliation "
        "of unclear outcomes, audit trails, and secure access with Keycloak, RBAC and "
        "maker-checker approvals. Also delivers Odoo 15 to 19 customization for e-commerce, "
        "transport, accounting and inventory operations.",
        "Inter",
        10.5,
    )

    heading(pdf, "Experience")
    role(pdf, "Software Engineer", "rmz", "Nov 2025 – Present  ·  Full-time  ·  On-site, Damascus")
    block(
        pdf,
        5,
        "Backend engineer on the Wafra Pay digital wallet, Al Sharq Bank's Fintech Studio "
        "e-banking platform, and the Wafra KYC service; Odoo 19 developer on the Mawjud "
        "e-commerce platform.",
        "Inter",
        10.5,
    )
    bullets(
        pdf,
        [
            "Wafra Pay. Designed and built the wallet backend (FastAPI, SQLAlchemy, PostgreSQL, Alembic) as a modular monolith: registration, OTP authentication, wallet provisioning, P2P transfers, QR merchant payments and bill payments.",
            "Designed transaction safety around server-issued idempotency references and persisted payment intents. Resolved ambiguous ledger outcomes through reconciliation, a background sweeper and classified connector responses.",
            "Built merchant onboarding (KYB), agent escrow cash-out, maker-checker payment limits, and bank deposit matching from statement lines with full or partial credits and an audit trail.",
            "Built the loyalty module: an earn and redeem ledger with dynamic earning rules, cashback, vouchers and fee waivers. Wrote a Flask connector to the Fineract ledger for agent cash-out and own-account bank withdrawals.",
            "Implemented staff RBAC, separate JWT audiences, append-only audit trails and correlation IDs. Contributed to the React and TypeScript staff console and customer web app.",
            "Fintech Studio. Developed Flask and FastAPI services for the customer e-banking application and staff dashboard, secured with Keycloak and exposed through WSO2 API Manager. Covered bill presentment, mobile operator payments, reversals and corporate onboarding.",
            "Built bill-payment orchestration for biller catalogs, scheduled operations and reversal retries, using Celery periodic tasks and Redis locks to handle concurrency and provider limits.",
            "Implemented payment state machines and voucher workflows for MTN, Syriatel and SEP, and corrected SOAP request signing for accepted provider operations.",
            "Added Keycloak-based financial PIN, password recovery, lockout, trusted-device and role workflows, plus maker-checker approvals for corporate, merchant and dashboard changes.",
            "Wafra KYC. Built the service behind one API: document OCR (including Arabic and Syrian ID), MRZ and barcode parsing, liveness and face matching, configurable flow rules, and start/status and approval webhooks.",
            "Added staff verification workflows and public verification links, and staff review holds in the wallet for mismatched customer data.",
            "Mawjud. Built multi-store warehouse access isolation, salary-advance settlement, pricing approvals, XLSX sales reports, a sales reconciliation report and a negative-stock guard. Wrote tests for MTO API orders covering stock, valuation and store isolation.",
            "Hardened the Mevcut price and catalog sync with company scoping, concurrency-error recovery and per-warehouse pause. Set up GitHub Actions deployment to staging and guarded production, and staged a read-only MCP connector.",
        ],
    )
    role(pdf, "Backend Developer", "MadFox Solutions", "Aug 2024 – Nov 2025  ·  Full-time  ·  On-site, Syria")
    block(
        pdf,
        5,
        "Backend developer on banking web and mobile applications and on Odoo-based commerce platforms.",
        "Inter",
        10.5,
    )
    bullets(
        pdf,
        [
            "JumlaTech. Built REST APIs for the consumer, sales, delivery and money-collection applications. Customized the Odoo 15 sales flow, Cash Van inventory, warehouse assignments, and delivery and dropship pickings.",
            "Al Hazim. Developed JWT-authenticated Odoo backend APIs for travel bookings, services and orders.",
            "Banking services. Built Flask microservices and REST APIs for banking web and mobile apps used by customers, agents and operations teams. Supported production debugging, data integrity and service-to-service integrations. Also customized Odoo modules across sales, HR, inventory, warehouses and delivery.",
        ],
    )
    role(
        pdf,
        "Software Engineer",
        "ARAMED (Arabian Medical Enterprises)",
        "Dec 2023 – Aug 2024  ·  Full-time  ·  Remote",
    )
    block(pdf, 5, "Odoo 15 ERP development for a medical enterprise.", "Inter", 10.5)
    bullets(
        pdf,
        [
            "Developed and customized the company's Odoo 15 ERP across accounting, inventory, sales and purchasing, including custom views, reports and simple approval steps. Helped fix day-to-day ERP issues.",
        ],
    )

    heading(pdf, "Selected projects")
    role(pdf, "TAJ", "Freelance  ·  Transport operations and ERP, Odoo 17 migrated to 19", "")
    bullets(
        pdf,
        [
            "Took part in migrating the Odoo addons from 17 to 19 on Odoo.sh, including invoice and purchase order layouts with sales VAT, and built FX-aware bank reconciliation.",
            "Built transport-trip modules covering resource assignments, audited milestones, proof of delivery, shipment requirements and route matching by trip type. Improved customer trip reports and dispatch views.",
            "Integrated Navirec fleet tracking with emailed XLSX reports, including client tracking reports by truck, trailer and driver. Added aged-report recipient settings in Accounting.",
        ],
    )
    role(pdf, "LoveLightClick (ClickOps)", "Freelance  ·  Photography platform, Odoo 17 and React", "")
    bullets(
        pdf,
        [
            "Built gallery, package and ordering APIs for a React parent-ordering app, and contributed to the frontend, including prepaid balances, checkout upsell and job-based order grouping.",
            "Integrated Stripe and Ziina checkout with webhook handling and a payment audit log.",
            "Built photo-job tools: class uploads, QR shooting status, ZIP exports, guardian reports and WhatsApp messaging.",
            "Added preorder credit handling, guardian management on preorder lists, and checkout package suggestions with job-based filtering.",
        ],
    )

    heading(pdf, "Skills")
    for label, text in [
        ("Backend & APIs", "Python, FastAPI, Flask, REST APIs, SQLAlchemy, Alembic, Microservices, Modular Monoliths, Pytest"),
        ("Data & Reliability", "PostgreSQL, SQL, Redis, Celery (periodic tasks), Redis Locks, Idempotency, Reconciliation, Payment State Machines, Webhooks"),
        ("Fintech & Security", "Apache Fineract, Keycloak, WSO2 API Manager, JWT, RBAC, OTP, KYB / KYC, Audit Logging, MTN / Syriatel / SEP, Stripe, Ziina"),
        ("Odoo / ERP", "Odoo 15 / 17 / 19, ORM, Custom Modules, XML Views, QWeb and XLSX Reports, Odoo.sh, Accounting, Inventory, Sales, Purchasing, HR"),
        ("Frontend", "React, TypeScript, JavaScript (contributions to staff and customer web apps)"),
        ("Delivery", "Docker, Git, GitHub Actions (CI/CD), Production Debugging"),
    ]:
        block(pdf, 5, f"{label}: {text}", "Inter", 10)

    heading(pdf, "Education")
    block(pdf, 5.5, "B.Sc. in Information Technology Engineering", "Inter", 11, "B")
    block(pdf, 5.2, "Damascus University, Syria  ·  2019 – 2024", "Inter", 10.5)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(OUT))
    print(OUT, OUT.stat().st_size)


if __name__ == "__main__":
    main()
