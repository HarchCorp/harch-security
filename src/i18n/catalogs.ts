// Per-family message catalogs, merged into one namespace tree per locale.
import enCommon from "../messages/en/common.json";
import enHome from "../messages/en/home.json";
import enCompany from "../messages/en/company.json";
import enContact from "../messages/en/contact.json";
import enCapabilities from "../messages/en/capabilities.json";
import enIndustries from "../messages/en/industries.json";
import enAudiences from "../messages/en/audiences.json";
import enPlatform from "../messages/en/platform.json";
import enTrust from "../messages/en/trust.json";
import enKnowledge from "../messages/en/knowledge.json";
import enLegal from "../messages/en/legal.json";
import enSeo from "../messages/en/seo.json";

import frCommon from "../messages/fr/common.json";
import frHome from "../messages/fr/home.json";
import frCompany from "../messages/fr/company.json";
import frContact from "../messages/fr/contact.json";
import frCapabilities from "../messages/fr/capabilities.json";
import frIndustries from "../messages/fr/industries.json";
import frAudiences from "../messages/fr/audiences.json";
import frPlatform from "../messages/fr/platform.json";
import frTrust from "../messages/fr/trust.json";
import frKnowledge from "../messages/fr/knowledge.json";
import frLegal from "../messages/fr/legal.json";
import frSeo from "../messages/fr/seo.json";

export const CATALOGS = {
  en: {
    common: enCommon,
    home: enHome,
    company: enCompany,
    contact: enContact,
    capabilities: enCapabilities,
    industries: enIndustries,
    audiences: enAudiences,
    platform: enPlatform,
    trust: enTrust,
    knowledge: enKnowledge,
    legal: enLegal,
    seo: enSeo,
  },
  fr: {
    common: frCommon,
    home: frHome,
    company: frCompany,
    contact: frContact,
    capabilities: frCapabilities,
    industries: frIndustries,
    audiences: frAudiences,
    platform: frPlatform,
    trust: frTrust,
    knowledge: frKnowledge,
    legal: frLegal,
    seo: frSeo,
  },
} as const;
