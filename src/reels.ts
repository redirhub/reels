/* Registry of every reel. Remotion Studio, the renderer (scripts/render.mjs)
   and the gallery app all read this list, so adding a reel here publishes it
   everywhere. */
import type { ComponentType } from 'react';
import { LANDSCAPE, VERTICAL } from './remotion/brand/tokens';
import { HomepageExplainer } from './remotion/reels/homepage-explainer/HomepageExplainer';
import { homepageExplainerDefaults } from './remotion/reels/homepage-explainer/props';
import { FreeCoffee } from './remotion/reels/free-coffee/FreeCoffee';
import { freeCoffeeDefaults } from './remotion/reels/free-coffee/props';
import { QrNoReprint } from './remotion/reels/qr-no-reprint/QrNoReprint';
import { qrNoReprintDefaults } from './remotion/reels/qr-no-reprint/props';
import { RedirectDomain, REDIRECT_DOMAIN_SECONDS } from './remotion/reels/redirect-domain/RedirectDomain';
import { EzMarketingStory } from './remotion/reels/ezmarketing-story/EzMarketingStory';
import { ezMarketingDefaults } from './remotion/reels/ezmarketing-story/props';
import { TOTAL as EZMARKETING_SECONDS } from './remotion/reels/ezmarketing-story/timeline';
import { redirectDomainDefaults } from './remotion/reels/redirect-domain/props';
import { ForwardDomains, FORWARD_DOMAINS_SECONDS } from './remotion/reels/forward-domains/ForwardDomains';
import { forwardDomainsDefaults } from './remotion/reels/forward-domains/props';
import { ChangeDomain, CHANGE_DOMAIN_SECONDS } from './remotion/reels/change-domain/ChangeDomain';
import { changeDomainDefaults } from './remotion/reels/change-domain/props';
import { BulkRedirects, BULK_REDIRECTS_SECONDS } from './remotion/reels/bulk-redirects/BulkRedirects';
import { bulkRedirectsDefaults } from './remotion/reels/bulk-redirects/props';
import { WhereDoesItGo1, WHERE_DOES_IT_GO_1_SECONDS } from './remotion/reels/where-does-it-go-1/WhereDoesItGo1';

export type Reel = {
    /** Composition id and output filename (`out/<id>.mp4`). Letters, numbers, dashes. */
    id: string;
    title: string;
    description: string;
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    component: ComponentType<any>;
    defaultProps: Record<string, unknown>;
    durationInSeconds: number;
    width: number;
    height: number;
    fps: number;
};

export const reels: Reel[] = [
    {
        id: 'qr-no-reprint',
        title: '10,000 flyers printed. Then the site changed.',
        description: 'A printed QR campaign hits a 404 after a site change; RedirHub flags it and the destination is fixed in one field. No reprint.',
        component: QrNoReprint,
        defaultProps: qrNoReprintDefaults,
        durationInSeconds: 30,
        ...VERTICAL,
    },
    {
        id: 'homepage-explainer',
        title: 'What is RedirHub? (homepage explainer)',
        description: '60s landscape explainer for first-time visitors: keep the link, change the destination. Domain redirects, migrations, branded links & QR, monitoring.',
        component: HomepageExplainer,
        defaultProps: homepageExplainerDefaults,
        durationInSeconds: 60,
        ...LANDSCAPE,
    },
    {
        id: 'free-coffee',
        title: 'Free coffee? (broken link, fixed)',
        description: 'Sound-designed short, no voiceover: a bait link 404s, the fix happens in RedirHub in the next tab (Edit link → new destination → Save changes), and the same click now lands on the joke.',
        component: FreeCoffee,
        defaultProps: freeCoffeeDefaults,
        durationInSeconds: 16,
        ...VERTICAL,
    },
    {
        id: 'ezmarketing-story',
        title: 'EZMarketing: old links, fixed (customer story)',
        description: 'Customer story, text-only cut: after a company is sold, its old Careers link lands on a homepage; EZMarketing points the domain at RedirHub, sets up three redirects, and the same link lands on the new Jobs page.',
        component: EzMarketingStory,
        defaultProps: ezMarketingDefaults,
        durationInSeconds: EZMARKETING_SECONDS,
        ...VERTICAL,
    },
    {
        id: 'redirect-domain',
        title: 'How to redirect a domain to another domain (YouTube, W41)',
        description: 'RedirHub\'s first YouTube video (5:09): a 16:9 motion-graphics tutorial with voiceover. Three concepts (the 301 note, the DNS address book, the HTTPS ID card), then the walkthrough in the RedirHub dashboard, the private-window test and three checks.',
        component: RedirectDomain,
        defaultProps: redirectDomainDefaults,
        durationInSeconds: REDIRECT_DOMAIN_SECONDS,
        ...LANDSCAPE,
    },
    {
        id: 'forward-domains',
        title: 'How to forward multiple domains to one website (YouTube, W43)',
        description: 'A 16:9 motion-graphics tutorial with voiceover: why pointing every domain at your hosting makes copies, one main address with a 301 from every other domain, the three steps in RedirHub (Domain Redirect, Connect DNS, HTTPS), and the sixteen-address test.',
        component: ForwardDomains,
        defaultProps: forwardDomainsDefaults,
        durationInSeconds: FORWARD_DOMAINS_SECONDS,
        ...LANDSCAPE,
        fps: 60, // YouTube plays 1080p60: motion graphics move in half the step, so slides and pops stay smooth
    },
    {
        id: 'change-domain',
        title: 'How to change your domain name without losing SEO (YouTube, W44)',
        description: 'A 16:9 story-led tutorial with voiceover: an ice cream shop, Frosty Fusion, renames itself Frosty Bites without losing its spot on Google. Google ranks pages, the shortcut that melts a ranking, one-to-one 301s with a RedirHub Website Migration, telling Google, the test, the wobble and the two rules.',
        component: ChangeDomain,
        defaultProps: changeDomainDefaults,
        durationInSeconds: CHANGE_DOMAIN_SECONDS,
        ...LANDSCAPE,
        fps: 60,
    },
    {
        id: 'bulk-redirects',
        title: 'How to redirect hundreds of domains at once (YouTube, W46)',
        description: 'A 16:9 story-led tutorial with voiceover: Northway, a small software company, has two hundred domains to move to one website. A customer types a retired product\'s domain, meets a warning page and leaves. One spreadsheet gives every domain a door that opens properly, padlock included, and a way to hear the knock: the file, the import in RedirHub, pointing the domains, then visits.',
        component: BulkRedirects,
        defaultProps: bulkRedirectsDefaults,
        durationInSeconds: BULK_REDIRECTS_SECONDS,
        ...LANDSCAPE,
        fps: 60,
    },
    {
        id: 'where-does-it-go-1',
        title: 'Where Does It Go? #1 · relentless.com (YouTube, W50, v3)',
        description: 'A 16:9 trace with voiceover, script v3: type relentless.com and you land on Amazon. Built as one continuous animated world: the 1994 name, Amazon guarding its typos (and Cameroon\'s .cm), the twist (relentles.com is for sale), your own names, and the Redirect Checker.',
        component: WhereDoesItGo1,
        defaultProps: {},
        durationInSeconds: WHERE_DOES_IT_GO_1_SECONDS,
        ...LANDSCAPE,
        fps: 60,
    },
];
