import qualified Data.Map.Strict as Map
import Data.List

mulFirst3 cmp xs = foldl' (\a e -> a * (fst e)) 1 $ take 3 $ sortBy cmp $ xs

main :: IO ()
main = do
    contents <- readFile "1.txt"
    let nums = map (\x -> read x :: Int) $ lines contents
    let counter = Map.empty :: Map.Map Int Int
    let counts = Map.toList $ foldl' (\a e -> Map.insertWith (+) e 1 a) counter nums
    print $ mulFirst3 (\x y -> compare (snd y) (snd x)) counts
    print $ mulFirst3 (\x y -> compare (snd x) (snd y)) counts
