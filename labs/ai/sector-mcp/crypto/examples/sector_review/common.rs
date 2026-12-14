//! Small bounded reducers for compiled observations. All times use one explicit time base.
use std::collections::{BTreeMap, BTreeSet};

pub fn flag(v: bool) -> String {
    if v { "True" } else { "False" }.into()
}
pub fn number(n: Option<i64>) -> String {
    n.map_or_else(|| "None".into(), |v| v.to_string())
}

pub fn entries(rows: &[(u16, i64)]) -> Option<i64> {
    let mut seen = BTreeMap::new();
    for &(key, amount) in rows {
        if seen
            .insert(key, amount)
            .is_some_and(|prior| prior != amount)
        {
            return None;
        }
    }
    seen.values()
        .try_fold(0_i64, |total, value| total.checked_add(*value))
}
pub fn union_minutes(rows: &[(i64, Option<i64>)]) -> Option<i64> {
    let mut sorted = rows.to_vec();
    sorted.sort_unstable();
    let mut total = 0_i64;
    let mut right = i64::MIN;
    for (start, end) in sorted {
        let end = end?;
        if end < start {
            return None;
        }
        if end > right {
            total = total.checked_add(end.checked_sub(start.max(right))?)?;
        }
        right = right.max(end);
    }
    Some(total)
}
pub fn gaps(last: u16, rows: &[u16]) -> Vec<u16> {
    let present: BTreeSet<_> = rows.iter().copied().collect();
    (1..=last).filter(|id| !present.contains(id)).collect()
}
pub fn covers(start: i64, end: i64, at: i64, spread: i64) -> bool {
    spread >= 0
        && at.checked_sub(spread).is_some_and(|a| a >= start)
        && at.checked_add(spread).is_some_and(|b| b < end)
}
pub fn count<T: PartialEq>(list: &[T], target: T) -> usize {
    list.iter().filter(|x| **x == target).count()
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn missing_and_conflicting_events() {
        assert_eq!(entries(&[(1, 7), (1, 7)]), Some(7));
        assert_eq!(entries(&[(1, 7), (1, 8)]), None);
        assert_eq!(gaps(3, &[1, 3, 3]), [2]);
    }
    #[test]
    fn arithmetic_is_checked() {
        assert_eq!(entries(&[(1, i64::MAX), (2, 1)]), None);
        assert_eq!(union_minutes(&[(i64::MIN, Some(0))]), None);
        assert!(!covers(0, 20, i64::MAX, 1));
    }
    #[test]
    fn interval_edges() {
        assert!(covers(2, 4, 2, 0));
        assert!(!covers(2, 4, 3, 1));
        assert!(!covers(2, 4, 3, -1));
    }
    #[test]
    fn interval_quality() {
        assert_eq!(
            union_minutes(&[(10, Some(20)), (0, Some(10)), (4, Some(15))]),
            Some(20)
        );
        assert_eq!(union_minutes(&[(1, None)]), None);
        assert_eq!(union_minutes(&[(2, Some(1))]), None);
    }
}
