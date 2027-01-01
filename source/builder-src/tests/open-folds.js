// Helper for tests that click on the Start tab: opens its drop-downs (they are shut the first time a player sees the page).
module.exports = page => page.evaluate(() => { for (const id of ['houseRules', 'optRules', 'listRules', 'classPick', 'plans', 'gestaltBuilds', 'classBuilds', 'playStyles', 'classGuide', 'eitrGuide']) HELP_OPEN.add(id); render(); });
