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
import enGlossary from "../messages/en/glossary.json";
import enConcepts from "../messages/en/concepts.json";
import enIndustriesPages from "../messages/en/industries-pages.json";
import enAudiencesPages from "../messages/en/audiences-pages.json";
import enCorporate from "../messages/en/corporate.json";
import enCapabilityPages from "../messages/en/capabilities-pages.json";
import enTrustPages from "../messages/en/trust-pages.json";
import enResources from "../messages/en/resources.json";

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
import frGlossary from "../messages/fr/glossary.json";
import frConcepts from "../messages/fr/concepts.json";
import frIndustriesPages from "../messages/fr/industries-pages.json";
import frAudiencesPages from "../messages/fr/audiences-pages.json";
import frCorporate from "../messages/fr/corporate.json";
import frCapabilityPages from "../messages/fr/capabilities-pages.json";
import frTrustPages from "../messages/fr/trust-pages.json";
import frResources from "../messages/fr/resources.json";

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
    glossary: enGlossary,
    concepts: enConcepts,
    industriesPages: enIndustriesPages,
    audiencesPages: enAudiencesPages,
    corporate: enCorporate,
    capabilityPages: enCapabilityPages,
    trustPages: enTrustPages,
    resources: enResources,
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
    glossary: frGlossary,
    concepts: frConcepts,
    industriesPages: frIndustriesPages,
    audiencesPages: frAudiencesPages,
    corporate: frCorporate,
    capabilityPages: frCapabilityPages,
    trustPages: frTrustPages,
    resources: frResources,
  },
} as const;
