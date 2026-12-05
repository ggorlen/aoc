import qualified Data.Text as T
import Data.List (any)

main :: IO ()
main = do
    contents <- readFile "5.txt"
    let ranges = map (\xs -> map (\x -> read (T.unpack x) :: Int) xs) $ map (\x -> T.splitOn (T.pack "-") (T.pack x)) $ takeWhile (\x -> x /= "") $ lines contents
    let ids = map (\x -> read x :: Int) $ drop 1 $ dropWhile (\x -> x /= "") $ lines contents

    print $ length $ filter (\x -> any (\y -> x >= (head y) && x <= (head $ tail y)) ranges) ids

    -- TODO gotta merge ranges to avoid overcounting
    --for each range X, loop over other ranges Y:
    --    if Y.end is >= X.start && Y.start <= X.end:
    --        set X.start to Y.end + 1
    --    if Y.start is <= X.end && Y.end >= X.start:
    --        set X.end to Y.start - 1
    --let rangesWithoutOverlap = map (\x -> foldl' (\a e -> ... ) (head x, head $ tail x) ranges) ranges
    --print $ foldl' (\a e -> a + ((head $ tail e) - (head e))) 0 ranges
