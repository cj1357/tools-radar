export interface TagHubItem {
  slug: string;
  displayName: string;
  tools: any[];
  count: number;
}

const SPECIAL_TAG_SLUGS: Record<string, string> = {
  'c++': 'cpp',
  'c#': 'csharp',
  '.net': 'dotnet',
  'f#': 'fsharp',
};

/**
 * Normalize a raw tag label into a clean URL-safe slug.
 */
export function toTagSlug(rawTag: string): string {
  const trimmed = (rawTag || '').trim();
  if (!trimmed) return '';
  const lower = trimmed.toLowerCase();
  if (SPECIAL_TAG_SLUGS[lower]) {
    return SPECIAL_TAG_SLUGS[lower];
  }
  return lower.replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '');
}

/**
 * Collect all indexable tag hubs (>= 3 tools and slug length >= 2).
 */
export function getTagHubs(allTools: any[]): TagHubItem[] {
  const tagMap = new Map<string, TagHubItem>();

  for (const tool of allTools) {
    for (const rawTag of tool.tags || []) {
      const trimmed = (rawTag || '').trim();
      if (!trimmed) continue;
      const slug = toTagSlug(trimmed);
      if (!slug || slug.length < 2) continue;

      let entry = tagMap.get(slug);
      if (!entry) {
        entry = {
          slug,
          displayName: trimmed,
          tools: [],
          count: 0,
        };
        tagMap.set(slug, entry);
      }
      entry.tools.push(tool);
      entry.count += 1;
    }
  }

  return Array.from(tagMap.values())
    .filter((item) => item.count >= 3)
    .sort((a, b) => b.count - a.count);
}

/**
 * Return the set of tag slugs that have generated static landing pages.
 */
export function getValidTagSlugSet(allTools: any[]): Set<string> {
  return new Set(getTagHubs(allTools).map((t) => t.slug));
}
