#!/bin/sh
# Vercel skips a deployment on zero. Build on previews, missing Git history,
# and any change outside the reporting directory (including generated HTML).
[ "$VERCEL_ENV" = production ] && [ -n "$VERCEL_GIT_PREVIOUS_SHA" ] || exit 1
git diff --quiet "$VERCEL_GIT_PREVIOUS_SHA" HEAD -- . ':(exclude)seo/**' || exit 1
# Always honour an explicit rebuild of the same tree.
git diff --quiet "$VERCEL_GIT_PREVIOUS_SHA" HEAD -- seo
[ $? = 1 ] || exit 1
exit 0
