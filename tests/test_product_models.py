import unittest
import numpy as np
import pandas as pd
from china_ppi_nowcast.product.data import canonicalize,catalog_from,feature_row,identity,active_products
from china_ppi_nowcast.product.models import ProductEstimator,ALL_MODELS


def fixture():
    rows=[]
    for month,base in [('2025-12',100.),('2026-01',110.),('2026-02',121.)]:
        for window,bump,pub in [('1-10',0.,14),('11-20',10.,24),('21-end',30.,28)]:
            for i in range(50):
                name=f'商品{i}(规格A)'
                if i==49 and month!='2025-12':name='新产品(规格B)'
                rows.append(dict(release_month=month,window=window,product_name_cn=name,unit_cn='吨',
                    price_cny=base+bump+i,change_pct=0.,category_cn='一、黑色金属',
                    published_at=f'{month}-{pub:02d}T09:30:00+08:00',retrieved_at=f'{month}-{pub:02d}T02:00:00Z',
                    source_url=f'https://example.test/{month}/{window}',content_sha256=month+window))
    return pd.DataFrame(rows)


class ProductTests(unittest.TestCase):
    def setUp(self):
        self.x=canonicalize(fixture());self.c=catalog_from(self.x)

    def test_identity_format_not_specification(self):
        self.assertEqual(identity(' 铜 （1＃） ','吨'),identity('铜(1#)','吨'))
        self.assertNotEqual(identity('铜(1#)','吨'),identity('铜(2#)','吨'))
        self.assertNotEqual(identity('铜(1#)','吨'),identity('铜(1#)','千克'))

    def test_twentieth_uses_only_second_windows(self):
        x,m=feature_row(self.x,self.c,'2026-01','twentieth','2026-01-25T00:00:00Z')
        key='price__'+identity('商品0(规格A)','吨')
        self.assertAlmostEqual(x[key],100*np.log(120/110))
        self.assertEqual(set(m['sources']),{'2025-12:11-20','2026-01:11-20'})

    def test_final_uses_arithmetic_level_means(self):
        x,m=feature_row(self.x,self.c,'2026-01','final','2026-01-25T00:00:00Z')
        key='price__'+identity('商品0(规格A)','吨')
        self.assertAlmostEqual(x[key],100*np.log(115/105))
        self.assertFalse(any('21-end' in k for k in m['sources']))

    def test_early_never_sees_second_window(self):
        x,m=feature_row(self.x,self.c,'2026-01','early','2026-01-15T00:00:00Z')
        self.assertEqual(set(m['sources']),{'2025-12:1-10','2026-01:1-10'})
        with self.assertRaisesRegex(ValueError,'unavailable source release'):
            feature_row(self.x,self.c,'2026-01','twentieth','2026-01-15T00:00:00Z')

    def test_structural_missing_and_basket_transition(self):
        x,m=feature_row(self.x,self.c,'2026-01','twentieth','2026-01-25T00:00:00Z')
        self.assertTrue(pd.isna(x['price__'+identity('新产品(规格B)','吨')]))
        self.assertEqual(len(active_products(self.c,'2026-01')),50)
        self.assertNotEqual(active_products(self.c,'2025-12'),active_products(self.c,'2026-01'))
        xx,_=feature_row(self.x,self.c,'2026-02','twentieth','2026-02-25T00:00:00Z')
        self.assertTrue(np.isfinite(xx['price__'+identity('新产品(规格B)','吨')]))

    def test_pipeline_missing_is_not_structural(self):
        with self.assertRaisesRegex(ValueError,'50 unique'):
            canonicalize(fixture().iloc[1:])
        corrupt=self.x[~(self.x.release_month.eq('2026-01')&self.x.window.eq('11-20')&self.x.product_name.eq('商品0(规格A)'))]
        with self.assertRaisesRegex(ValueError,'unexpected missing'):
            feature_row(corrupt,self.c,'2026-01','twentieth','2026-01-25T00:00:00Z')

    def test_retrieval_cutoff(self):
        late=self.x.copy();late['retrieved_at']=pd.Timestamp('2026-03-01',tz='UTC')
        with self.assertRaisesRegex(ValueError,'unavailable source release'):
            feature_row(late,self.c,'2026-01','twentieth','2026-01-25T00:00:00Z')
        _,m=feature_row(late,self.c,'2026-01','twentieth','2026-01-25T00:00:00Z',False)
        self.assertEqual(m['realtime_status'],'pseudo_real_time')

    def test_cancelled_first_window_midpoint_is_per_product_and_audited(self):
        raw=fixture()
        raw=raw[~(raw.release_month.eq('2026-02') & raw.window.eq('1-10'))]
        x=canonicalize(raw)
        catalog=catalog_from(x)
        cutoff='2026-02-25T00:00:00Z'
        pid=identity('商品0(规格A)','吨')
        key='price__'+pid
        expected=(140.+131.)/2
        # Midpoint is between the prior third and current second ten-day
        # *price levels*, not between the reported percentage changes.
        with self.assertRaisesRegex(ValueError,'unavailable source release'):
            feature_row(x,catalog,'2026-02','early',cutoff)
        early,metadata=feature_row(x,catalog,'2026-02','early',cutoff,impute_missing_first=True)
        self.assertAlmostEqual(early[key],100*np.log(expected/110.))
        self.assertEqual(set(metadata['sources']),{'2026-01:21-end','2026-02:11-20','2026-01:1-10'})
        self.assertEqual(metadata['imputations']['2026-02:1-10']['matched_products'],50)
        self.assertEqual(metadata['imputations']['2026-02:1-10']['method'],'arithmetic_midpoint_absolute_price')
        final,meta=feature_row(x,catalog,'2026-02','final',cutoff,impute_missing_first=True)
        self.assertAlmostEqual(final[key],100*np.log(((expected+131.)/2)/115.))
        carry,_=feature_row(x,catalog,'2026-02','early_carry',cutoff,impute_missing_first=True)
        self.assertAlmostEqual(carry['carry__'+pid],100*np.log(expected/140.))
        direct,raw_meta=feature_row(x,catalog,'2026-02','twentieth',cutoff,impute_missing_first=True)
        self.assertAlmostEqual(direct[key],100*np.log(131./120.))
        self.assertNotIn('imputations',raw_meta)
        # No extrapolation using future data before the 11-20 publication.
        with self.assertRaisesRegex(ValueError,'unavailable source release'):
            feature_row(x,catalog,'2026-02','early','2026-02-20T00:00:00Z',impute_missing_first=True)

    def test_prior_holiday_reconstruction_uses_only_available_boundary_prices(self):
        x=self.x[self.x.observation_period.ne('2026-01:1-10')]
        args=(x,self.c,'2026-02','early','2026-02-15T00:00:00Z')
        values,meta=feature_row(*args,midpoint_first_windows=['2026-01'])
        key='price__'+identity('商品0(规格A)','吨')
        self.assertAlmostEqual(values[key],100*np.log(121/125))
        self.assertEqual(set(meta['sources']),{'2025-12:21-end','2026-01:11-20','2026-02:1-10'})
        self.assertEqual(meta['imputations']['2026-01:1-10']['matched_products'],49)
        with self.assertRaisesRegex(ValueError,'unavailable source release'):
            feature_row(*args,midpoint_first_windows=['2026-02'])

    def test_fold_local_preprocessing_and_order(self):
        X=pd.DataFrame({'a':[1.,2.,3.,4.,5.,6.],'future':[np.nan]*6,'partial':[np.nan,2.,3.,4.,5.,6.]})
        y=pd.Series([.1,.2,.3,.4,.5,.6])
        m=ProductEstimator('ridge').fit(X,y)
        self.assertNotIn('future',m.columns_)
        np.testing.assert_allclose(m.predict(X),m.predict(X[['partial','future','a']]))
        stable=ProductEstimator('ridge',stable=True).fit(X,y)
        self.assertEqual(stable.columns_,['a'])

    def test_older_title_date_formats(self):
        from china_ppi_nowcast.time import parse_release_title
        from china_ppi_nowcast.ingest.nbs import PPI_TITLE_RE
        self.assertEqual(parse_release_title('流通领域重要生产资料市场价格变动情况（2014年1月11—20日）')[0], '2014-01')
        self.assertEqual(parse_release_title('流通领域重要生产资料市场价格变动情况（2018年1月1日-10日）')[0], '2018-01')
        self.assertIsNotNone(PPI_TITLE_RE.search('2014年1月份工业生产者价格变动情况'))

    def test_discovery_excludes_questions_quoting_release_titles(self):
        from china_ppi_nowcast.ingest.history_search import is_release_url
        self.assertFalse(is_release_url('https://www.stats.gov.cn/hd/lyzx/zxgk/202405/t20240524_1953441.html'))
        self.assertTrue(is_release_url('https://www.stats.gov.cn/sj/zxfb/202302/t20230203_1898426.html'))
        self.assertFalse(is_release_url('https://example.test/sj/zxfb/fake.html'))

    def test_retains_all_families(self):
        self.assertEqual(set(ALL_MODELS),{'ridge','histgb','xgboost','catboost','lightgbm',
            'sector_first','random_forest','economic_ml_hybrid','direct_tracker'})


if __name__=='__main__':unittest.main()
