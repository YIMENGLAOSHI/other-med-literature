"""名册校准（严格版）：拼音变体 + 作者级单位核对到院系/附属医院层级。

收紧点（对应 2026-12-19 复核结论）：
  1. 只认该作者自己的 AffiliationInfo，不认论文整体单位；
  2. 单位串必须落到院系/教研室/附属医院层级，只匹配到校名一律不算 high；
  3. 姓名比对用全拼精确比对（ForeName 完整时）或首字母串全等，不再允许单字母前缀放宽；
  4. 同校同名、或缩写仅“姓+单字母”的变体，一律 ambiguous，排除出可用集，不计入召回；
  5. 作者单位落在同校**其他**院系关键词上时，判 ambiguous（跨院系同名）。

confidence：
  high     全拼变体 + 院系/科室命中
  medium   全拼变体 + 学院命中且无冲突科室
  low      双字母缩写变体命中
  ambiguous 单字母缩写 / 同校同名 / 院系冲突

用法：python scripts/calibrate.py 北医|中山医 [样本量]
输出：metadata/calibration_<机构>.jsonl（断点续跑）
"""
import json
import os
import random
import re
import sys
import time
import xml.etree.ElementTree as ET

import requests
from pypinyin import lazy_pinyin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from common import UA  # noqa: E402

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
SEED = 20261219

SCHOOL = {
    "北京大学医学部": {
        "unit_tokens": ["School of Basic Medical Sciences", "School of Pharmaceutical Sciences",
                        "School of Nursing", "Peking University Health Science Center"],
        "broad": ["Peking University"],
    },
    "河北医科大学": {
        "unit_tokens": ["Hebei Medical University", "Hebei Medical University, Shijiazhuang"],
        "broad": ["Hebei Medical University"],
    },
    "同济大学": {
        "unit_tokens": ["Tongji University School of Medicine", "Tongji University"],
        "broad": ["Tongji University"],
    },
    "复旦大学": {
        "unit_tokens": ["Fudan University", "Zhongshan Hospital", "Huashan Hospital"],
        "broad": ["Fudan University"],
    },
    "上海交通大学": {
        "unit_tokens": ["Shanghai Jiao Tong University School of Medicine",
                        "Shanghai Jiao Tong University", "Shanghai Jiao Tong University Affiliated"],
        "broad": ["Shanghai Jiao Tong University"],
    },
    "上海中医药大学": {
        "unit_tokens": ["Shanghai University of Traditional Chinese Medicine", "Shuguang Hospital",
                        "Longhua Hospital", "Yueyang Hospital"],
        "broad": ["Shanghai University of Traditional Chinese Medicine"],
    },
    "中山大学中山医学院": {
        "unit_tokens": ["Zhongshan School of Medicine"],
        "broad": ["Sun Yat-sen University"],
    },
    "北京中医药大学": {
        "unit_tokens": ["Beijing University of Chinese Medicine", "Dongzhimen Hospital"],
        "broad": ["Beijing University of Chinese Medicine"],
    },
    "北京协和医学院": {
        "unit_tokens": ["Peking Union Medical College Hospital", "Peking Union Medical College",
                        "Chinese Academy of Medical Sciences", "CAMS"],
        "broad": ["Peking Union Medical College", "Chinese Academy of Medical Sciences"],
    },
    "首都医科大学": {
        "unit_tokens": ["Capital Medical University", "Xuanwu Hospital", "Beijing Chaoyang Hospital",
                        "Chao-Yang Hospital", "Beijing Friendship Hospital", "Beijing Tiantan Hospital",
                        "Tiantan Hospital", "Beijing Anzhen Hospital", "Anzhen Hospital"],
        "broad": ["Capital Medical University"],
    },
    "天津中医药大学": {
        "unit_tokens": ["Tianjin University of Traditional Chinese Medicine",
                        "First Teaching Hospital of Tianjin University of Traditional Chinese Medicine",
                        "Second Teaching Hospital of Tianjin University of Traditional Chinese Medicine",
                        "First Affiliated Hospital of Tianjin University of Traditional Chinese Medicine",
                        "Second Affiliated Hospital of Tianjin University of Traditional Chinese Medicine"],
        "broad": ["Tianjin University of Traditional Chinese Medicine"],
    },
    "天津医科大学": {
        "unit_tokens": ["Tianjin Medical University", "Tianjin Medical University General Hospital",
                        "General Hospital of Tianjin Medical University",
                        "Second Hospital of Tianjin Medical University", "Airport Hospital"],
        "broad": ["Tianjin Medical University"],
    },
    "承德医学院": {
        "unit_tokens": ["Chengde Medical University", "Chengde Medical College",
                        "Affiliated Hospital of Chengde Medical University",
                        "Chengde Medical University Affiliated Hospital"],
        "broad": ["Chengde Medical University", "Chengde Medical College"],
    },
    "河北中医药大学": {
        "unit_tokens": ["Hebei University of Chinese Medicine",
                        "Hebei University of Traditional Chinese Medicine",
                        "Hebei College of Traditional Chinese Medicine",
                        "Hebei Provincial Hospital of Traditional Chinese Medicine",
                        "Hebei Academy of Traditional Chinese Medicine",
                        "Hebei Academy of Chinese Medicine Sciences"],
        "broad": ["Hebei University of Chinese Medicine",
                  "Hebei University of Traditional Chinese Medicine",
                  "Hebei College of Traditional Chinese Medicine"],
    },
    "邢台医学院": {
        "unit_tokens": ["Xingtai Medical College", "Xingtai Medical University",
                        "Xingtai Central Hospital", "Xingtai People's Hospital"],
        "broad": ["Xingtai Medical College", "Xingtai Medical University",
                  "Xingtai Central Hospital", "Xingtai People's Hospital"],
    },
    "山西医科大学": {
        "unit_tokens": ["Shanxi Medical University", "Shanxi Medical University School of Pharmacy",
                        "Shanxi Medical University School of Pharmaceutical Science",
                        "Shanxi Medical University School of Forensic Medicine"],
        "broad": ["Shanxi Medical University"],
    },
    "山西医药学院": {
        "unit_tokens": ["Shanxi Medical College", "Shanxi Medical University Fenyang College",
                        "Fenyang College of Shanxi Medical University"],
        "broad": ["Shanxi Medical College", "Shanxi Medical University Fenyang College"],
    },
    "长治医学院": {
        "unit_tokens": ["Changzhi Medical College", "Changzhi Medical University",
                        "Heping Hospital", "Heji Hospital"],
        "broad": ["Changzhi Medical College", "Changzhi Medical University"],
    },
    "内蒙古医科大学": {
        "unit_tokens": ["Inner Mongolia Medical University",
                        "Affiliated Hospital of Inner Mongolia Medical University",
                        "Inner Mongolia Medical College"],
        "broad": ["Inner Mongolia Medical University", "Inner Mongolia Medical College"],
    },
    "晋中健康学院": {
        "unit_tokens": ["Jinzhong Health College", "Jinzhong Health Vocational College",
                        "Shanxi Medical University Jinci College"],
        "broad": ["Jinzhong Health College", "Jinzhong Health Vocational College",
                  "Shanxi Medical University Jinci College"],
    },
    "山西大同大学医学院": {
        "unit_tokens": ["Shanxi Datong University", "Medical College of Shanxi Datong University",
                        "School of Medicine, Shanxi Datong University"],
        "broad": ["Shanxi Datong University"],
    },
    "河北北方学院": {
        "unit_tokens": ["Hebei North University", "School of Basic Medical Sciences, Hebei North University",
                        "First Affiliated Hospital of Hebei North University"],
        "broad": ["Hebei North University"],
    },
    "承德护理职业学院": {
        "unit_tokens": ["Chengde Nursing Vocational College", "Chengde Nursing College",
                        "Chengde Health School"],
        "broad": ["Chengde Nursing Vocational College", "Chengde Nursing College"],
    },
    "中国医科大学": {
        "unit_tokens": ["China Medical University", "First Hospital of China Medical University",
                        "Shengjing Hospital of China Medical University"],
        "broad": ["China Medical University"],
    },
    "大连医科大学": {
        "unit_tokens": ["Dalian Medical University", "First Affiliated Hospital of Dalian Medical University",
                        "Second Affiliated Hospital of Dalian Medical University"],
        "broad": ["Dalian Medical University"],
    },
    "锦州医科大学": {
        "unit_tokens": ["Jinzhou Medical University", "First Affiliated Hospital of Jinzhou Medical University"],
        "broad": ["Jinzhou Medical University"],
    },
    "辽宁中医药大学": {
        "unit_tokens": ["Liaoning University of Traditional Chinese Medicine",
                        "Affiliated Hospital of Liaoning University of Traditional Chinese Medicine",
                        "Liaoning Provincial Hospital of Traditional Chinese Medicine"],
        "broad": ["Liaoning University of Traditional Chinese Medicine"],
    },
    "吉林医药学院": {
        "unit_tokens": ["Jilin Medical University", "Affiliated Hospital of Jilin Medical University",
                        "Jilin Medical University Affiliated Hospital", "Jilin 465 Hospital"],
        "broad": ["Jilin Medical University"],
    },
    "牡丹江医科大学": {
        "unit_tokens": ["Mudanjiang Medical University", "Hongqi Hospital",
                        "Affiliated Hongqi Hospital of Mudanjiang Medical University"],
        "broad": ["Mudanjiang Medical University"],
    },
    "黑龙江中医药大学": {
        "unit_tokens": ["Heilongjiang University of Chinese Medicine",
                        "Second Affiliated Hospital of Heilongjiang University of Chinese Medicine",
                        "Heilongjiang University of Traditional Chinese Medicine"],
        "broad": ["Heilongjiang University of Chinese Medicine",
                  "Heilongjiang University of Traditional Chinese Medicine"],
    },
    "齐齐哈尔医学院": {
        "unit_tokens": ["Qiqihar Medical University",
                        "First Affiliated Hospital of Qiqihar Medical University"],
        "broad": ["Qiqihar Medical University"],
    },
    # b12：按可枚举规模排序后的四校（中医类）
    "山东中医药大学": {
        "unit_tokens": ["Shandong University of Traditional Chinese Medicine",
                        "Affiliated Hospital of Shandong University of Traditional Chinese Medicine",
                        "Shandong Provincial Hospital of Traditional Chinese Medicine"],
        "broad": ["Shandong University of Traditional Chinese Medicine"],
    },
    "湖南中医药大学": {
        "unit_tokens": ["Hunan University of Chinese Medicine",
                        "Hunan University of Traditional Chinese Medicine",
                        "First Affiliated Hospital of Hunan University of Chinese Medicine",
                        "First Hospital of Hunan University of Chinese Medicine"],
        "broad": ["Hunan University of Chinese Medicine",
                  "Hunan University of Traditional Chinese Medicine"],
    },
    "江西中医药大学": {
        "unit_tokens": ["Jiangxi University of Traditional Chinese Medicine",
                        "Jiangxi University of Chinese Medicine",
                        "Affiliated Hospital of Jiangxi University of Traditional Chinese Medicine",
                        "Jiangxi Provincial Hospital of Traditional Chinese Medicine"],
        "broad": ["Jiangxi University of Traditional Chinese Medicine",
                  "Jiangxi University of Chinese Medicine"],
    },
    "陕西中医药大学": {
        "unit_tokens": ["Shaanxi University of Chinese Medicine",
                        "Shaanxi University of Traditional Chinese Medicine",
                        "Affiliated Hospital of Shaanxi University of Chinese Medicine",
                        "Affiliated Hospital of Shaanxi University of Traditional Chinese Medicine"],
        "broad": ["Shaanxi University of Chinese Medicine",
                  "Shaanxi University of Traditional Chinese Medicine"],
    },
    # b13：可枚举规模排序后的三校
    "山东第一医科大学": {
        "unit_tokens": ["Shandong First Medical University", "Shandong Provincial Hospital",
                        "Shandong Provincial Hospital Affiliated to Shandong First Medical University"],
        "broad": ["Shandong First Medical University", "Shandong Provincial Hospital"],
    },
    "山东医药大学": {
        "unit_tokens": ["Shandong Medical University", "Binzhou Medical University",
                        "Affiliated Hospital of Binzhou Medical University",
                        "Affiliated Hospital of Shandong Medical University"],
        "broad": ["Shandong Medical University", "Binzhou Medical University"],
    },
    "厦门医学院": {
        "unit_tokens": ["Xiamen Medical College",
                        "Second Affiliated Hospital of Xiamen Medical College"],
        "broad": ["Xiamen Medical College"],
    },
    "安徽中医药大学": {
        "unit_tokens": ["Anhui University of Chinese Medicine",
                        "First Affiliated Hospital of Anhui University of Chinese Medicine",
                        "Anhui Provincial Hospital of Chinese Medicine"],
        "broad": ["Anhui University of Chinese Medicine",
                  "Anhui Provincial Hospital of Chinese Medicine"],
    },
    "安徽医科大学": {
        "unit_tokens": ["Anhui Medical University",
                        "First Affiliated Hospital of Anhui Medical University"],
        "broad": ["Anhui Medical University"],
    },
    "南京中医药大学": {
        "unit_tokens": ["Nanjing University of Chinese Medicine",
                        "Jiangsu Province Hospital of Integrated Chinese and Western Medicine",
                        "Jiangsu Provincial Hospital of Integrated Chinese and Western Medicine",
                        "Affiliated Hospital of Integrated Traditional Chinese and Western Medicine, Nanjing University of Chinese Medicine"],
        "broad": ["Nanjing University of Chinese Medicine",
                  "Jiangsu Province Hospital of Integrated Chinese and Western Medicine",
                  "Jiangsu Provincial Hospital of Integrated Chinese and Western Medicine"],
    },
    "湖北中医药大学": {
        "unit_tokens": ["Hubei University of Chinese Medicine",
                        "Hubei Provincial Hospital of Integrated Chinese and Western Medicine",
                        "Hubei Provincial Hospital of Traditional Chinese and Western Medicine"],
        "broad": ["Hubei University of Chinese Medicine",
                  "Hubei Provincial Hospital of Integrated Chinese and Western Medicine"],
    },
    "广州中医药大学": {
        "unit_tokens": ["Guangzhou University of Chinese Medicine",
                        "Guangzhou University of Traditional Chinese Medicine",
                        "Guangdong Provincial Hospital of Chinese Medicine",
                        "Guangdong Provincial Hospital of Traditional Chinese Medicine",
                        "Second Affiliated Hospital of Guangzhou University of Chinese Medicine",
                        "Third Affiliated Hospital of Guangzhou University of Chinese Medicine"],
        "broad": ["Guangzhou University of Chinese Medicine",
                  "Guangzhou University of Traditional Chinese Medicine",
                  "Guangdong Provincial Hospital of Chinese Medicine"],
    },
    "河南医药大学": {
        "unit_tokens": ["Henan Medical University", "Xinxiang Medical University",
                        "First Affiliated Hospital of Xinxiang Medical University",
                        "First Affiliated Hospital of Henan Medical University"],
        "broad": ["Henan Medical University", "Xinxiang Medical University"],
    },
}

# 附属医院 → PMID 作者单位里的英文串（用于医院级核对，避免同名跨院误配）
HOSPITAL_TOKENS = {
    "复旦大学附属中山医院": ["Zhongshan Hospital"],
    "复旦大学附属华山医院": ["Huashan Hospital"],
    "复旦大学附属肿瘤医院": ["Cancer Hospital", "Shanghai Cancer Center"],
    "复旦大学附属妇产科医院": ["Obstetrics and Gynecology Hospital", "Maternity Hospital"],
    "复旦大学附属儿科医院": ["Children's Hospital of Fudan"],
    "复旦大学附属眼耳鼻喉科医院": ["Eye & ENT Hospital", "Eye and ENT Hospital"],
    "复旦大学附属金山医院": ["Jinshan Hospital"],
    # 上交导师库里的招生院系用简称
    "瑞金医院": ["Ruijin Hospital"],
    "仁济医院": ["Renji Hospital"],
    "新华医院": ["Xinhua Hospital"],
    "第九人民医院": ["Ninth People's Hospital"],
    "第六人民医院": ["Sixth People's Hospital"],
    "第一人民医院": ["Shanghai General Hospital", "First People's Hospital"],
    "儿童医学中心": ["Shanghai Children's Medical Center"],
    "儿童医院": ["Children's Hospital of Shanghai"],
    "胸科医院": ["Shanghai Chest Hospital"],
    "国际和平妇幼保健院": ["International Peace Maternity"],
    "同仁医院": ["Tongren Hospital"],
    "精神卫生中心": ["Mental Health Center"],
    "上海交通大学医学院附属瑞金医院": ["Ruijin Hospital"],
    "上海交通大学医学院附属仁济医院": ["Renji Hospital"],
    "上海交通大学医学院附属新华医院": ["Xinhua Hospital"],
    "上海交通大学医学院附属第九人民医院": ["Ninth People's Hospital"],
    "上海交通大学医学院附属第六人民医院": ["Sixth People's Hospital"],
    "上海交通大学医学院附属第一人民医院": ["Shanghai General Hospital", "First People's Hospital"],
    "上海交通大学医学院附属上海儿童医学中心": ["Shanghai Children's Medical Center"],
    "上海交通大学医学院附属儿童医院": ["Children's Hospital of Shanghai"],
    "上海交通大学医学院附属胸科医院": ["Shanghai Chest Hospital"],
    "上海交通大学医学院附属国际和平妇幼保健院": ["International Peace Maternity"],
    "上海交通大学医学院附属同仁医院": ["Tongren Hospital"],
    "上海中医药大学附属曙光医院": ["Shuguang Hospital"],
    "上海中医药大学附属龙华医院": ["Longhua Hospital"],
    "上海中医药大学附属岳阳中西医结合医院": ["Yueyang Hospital"],
    # b04：北京/天津四校
    "北京中医药大学东直门医院": ["Dongzhimen Hospital"],
    "北京中医药大学东方医院": ["Dongfang Hospital", "Oriental Hospital"],
    "北京协和医院": ["Peking Union Medical College Hospital", "PUMCH"],
    "首都医科大学宣武医院": ["Xuanwu Hospital", "Xuan Wu Hospital"],
    "首都医科大学附属北京朝阳医院": ["Beijing Chaoyang Hospital", "Chao-Yang Hospital"],
    "首都医科大学附属北京友谊医院": ["Beijing Friendship Hospital", "Friendship Hospital"],
    "首都医科大学附属北京天坛医院": ["Beijing Tiantan Hospital", "Tiantan Hospital"],
    "首都医科大学附属北京安贞医院": ["Beijing Anzhen Hospital", "Anzhen Hospital"],
    "天津中医药大学第一附属医院": [
        "First Teaching Hospital of Tianjin University of Traditional Chinese Medicine",
        "First Affiliated Hospital of Tianjin University of Traditional Chinese Medicine"],
    "天津中医药大学第二附属医院": [
        "Second Teaching Hospital of Tianjin University of Traditional Chinese Medicine",
        "Second Affiliated Hospital of Tianjin University of Traditional Chinese Medicine"],
    # b05
    "天津医科大学总医院": ["Tianjin Medical University General Hospital",
                    "General Hospital of Tianjin Medical University"],
    "天津医科大学第二医院": ["Second Hospital of Tianjin Medical University"],
    "天津医科大学总医院空港医院": ["Airport Hospital", "Tianjin Medical University General Hospital Airport",
                         "Tianjin Medical University General Hospital",
                         "General Hospital of Tianjin Medical University"],
    # b06
    "承德医学院附属医院": ["Affiliated Hospital of Chengde Medical University",
                    "Chengde Medical University Affiliated Hospital",
                    "Affiliated Hospital of Chengde Medical College",
                    "Chengde Medical College Affiliated Hospital"],
    "河北中医药大学第一附属医院（河北省中医院）": [
        "Hebei Provincial Hospital of Traditional Chinese Medicine",
        "Hebei Hospital of Traditional Chinese Medicine",
        "First Affiliated Hospital of Hebei University of Chinese Medicine",
        "First Affiliated Hospital, Hebei University of Chinese Medicine"],
    "河北中医药大学第二附属医院（河北省第七人民医院）": [
        "Hebei Seventh People's Hospital", "Seventh People's Hospital of Hebei",
        "Second Affiliated Hospital of Hebei University of Chinese Medicine"],
    "河北中医药大学第四附属医院（河北省中医药科学院）": [
        "Hebei Academy of Traditional Chinese Medicine",
        "Hebei Academy of Chinese Medicine Sciences",
        "Fourth Affiliated Hospital of Hebei University of Chinese Medicine"],
    # b07
    "邢台医学院附属医院（邢台市中心医院）": ["Xingtai Central Hospital", "Xingtai People's Hospital",
                                  "Affiliated Hospital of Xingtai Medical College"],
    # b08
    "长治医学院附属和平医院": ["Heping Hospital", "Affiliated Hospital of Changzhi Medical College"],
    "长治医学院附属和济医院": ["Heji Hospital", "Affiliated Hospital of Changzhi Medical College"],
    "内蒙古医科大学附属医院": ["Affiliated Hospital of Inner Mongolia Medical University",
                      "Inner Mongolia Medical University Affiliated Hospital"],
    # b10：辽宁四校
    "中国医科大学附属第一医院": ["First Hospital of China Medical University",
                       "First Affiliated Hospital of China Medical University"],
    "辽宁中医药大学附属医院": ["Affiliated Hospital of Liaoning University of Traditional Chinese Medicine",
                     "Liaoning University of Traditional Chinese Medicine Affiliated Hospital"],
    # b11：吉林/黑龙江四校
    "吉林医药学院附属医院": ["Affiliated Hospital of Jilin Medical University",
                    "Jilin Medical University Affiliated Hospital", "Jilin 465 Hospital"],
    "牡丹江医科大学附属红旗医院": ["Hongqi Hospital",
                        "Affiliated Hongqi Hospital of Mudanjiang Medical University"],
    "黑龙江中医药大学附属第二医院": ["Second Affiliated Hospital of Heilongjiang University of Chinese Medicine"],
    "齐齐哈尔医学院附属第一医院": ["First Affiliated Hospital of Qiqihar Medical University"],
    # b12：中医类四校附院
    "山东中医药大学附属医院": [
        "Affiliated Hospital of Shandong University of Traditional Chinese Medicine",
        "Shandong Provincial Hospital of Traditional Chinese Medicine",
        "Shandong University of Traditional Chinese Medicine Affiliated Hospital"],
    "湖南中医药大学第一附属医院": [
        "First Affiliated Hospital of Hunan University of Chinese Medicine",
        "First Hospital of Hunan University of Chinese Medicine",
        "Hunan University of Chinese Medicine First Affiliated Hospital"],
    "江西中医药大学附属医院": [
        "Affiliated Hospital of Jiangxi University of Traditional Chinese Medicine",
        "Jiangxi Provincial Hospital of Traditional Chinese Medicine",
        "Affiliated Hospital of Jiangxi University of Chinese Medicine"],
    "陕西中医药大学附属医院": [
        "Affiliated Hospital of Shaanxi University of Chinese Medicine",
        "Shaanxi University of Chinese Medicine Affiliated Hospital",
        "Affiliated Hospital of Shaanxi University of Traditional Chinese Medicine"],
    # b13
    "山东第一医科大学附属省立医院": [
        "Shandong Provincial Hospital",
        "Shandong Provincial Hospital Affiliated to Shandong First Medical University",
        "Shandong Provincial Hospital Affiliated to Shandong University"],
    "山东医药大学附属医院": [
        "Affiliated Hospital of Binzhou Medical University",
        "Binzhou Medical University Hospital",
        "Affiliated Hospital of Shandong Medical University"],
    "厦门医学院附属第二医院": [
        "Second Affiliated Hospital of Xiamen Medical College"],
    "安徽中医药大学第一附属医院（安徽省中医院）": [
        "First Affiliated Hospital of Anhui University of Chinese Medicine",
        "Anhui Provincial Hospital of Chinese Medicine"],
    "安徽医科大学第一附属医院": [
        "First Affiliated Hospital of Anhui Medical University"],
    "江苏省中西医结合医院": [
        "Jiangsu Province Hospital of Integrated Chinese and Western Medicine",
        "Jiangsu Provincial Hospital of Integrated Chinese and Western Medicine",
        "Affiliated Hospital of Integrated Traditional Chinese and Western Medicine, Nanjing University of Chinese Medicine"],
    "湖北省中西医结合医院": [
        "Hubei Provincial Hospital of Integrated Chinese and Western Medicine",
        "Hubei Provincial Hospital of Traditional Chinese and Western Medicine"],
    "广东省中医院": [
        "Guangdong Provincial Hospital of Chinese Medicine",
        "Guangdong Provincial Hospital of Traditional Chinese Medicine",
        "Second Affiliated Hospital of Guangzhou University of Chinese Medicine",
        "Guangzhou University of Chinese Medicine Second Affiliated Hospital"],
    "广州中医药大学第三附属医院": [
        "Third Affiliated Hospital of Guangzhou University of Chinese Medicine",
        "Guangzhou University of Chinese Medicine Third Affiliated Hospital"],
    "河南医药大学第一附属医院": [
        "First Affiliated Hospital of Xinxiang Medical University",
        "First Affiliated Hospital of Henan Medical University"],
}


def hospital_hit(unit, affs):
    """返回 (命中/未命中/未映射, 依据串)。"""
    # 协和的名单按科室挂了「北京协和医院·心内科」这类后缀，取医院级前缀再查
    toks = HOSPITAL_TOKENS.get(unit or "") or HOSPITAL_TOKENS.get((unit or "").split("·")[0])
    if not toks:
        return "unmapped", ""
    joined = " ".join(affs).lower()
    for t in toks:
        if t.lower() in joined:
            return "hit", t
    return "miss", toks[0]


# 中文科室 → 英文单位串关键词（用于院系级核对）
DEPT_TOKENS = {
    "生理学与病理生理学系": ["Physiology"],
    "病原生物学系": ["Microbiology", "Pathogen"],
    "中西医结合教研室": ["Integrative", "Chinese and Western"],
    "生物化学与分子生物学系": ["Biochemistry", "Molecular Biology"],
    "神经生物学系": ["Neurobiology", "Neuroscience"],
    "人体解剖与组织胚胎学系": ["Anatomy", "Histology", "Embryology"],
    "细胞生物学系": ["Cell Biology"],
    "心血管研究所": ["Cardiovascular"],
    "医学遗传学系": ["Medical Genetics", "Genetics"],
    "免疫学系": ["Immunology"],
    "病理学系": ["Pathology"],
    "医学生物信息学系": ["Biomedical Informatics", "Medical Informatics"],
    "药理学系": ["Pharmacology"],
    "药理学教研室": ["Pharmacology"],
    "药物化学": ["Medicinal Chemistry"],
    "化学生物学": ["Chemical Biology"],
    "药剂学": ["Pharmaceutics", "Pharmaceutical"],
    "生药学": ["Pharmacognosy", "Natural Medicines"],
    "药物分析学": ["Pharmaceutical Analysis"],
    "临床药学": ["Clinical Pharmacy", "Pharmacy Practice"],
    "人体解剖学教研室": ["Anatomy"],
    "组织胚胎学教研室": ["Histology", "Embryology"],
    "生物化学与分子生物学教研室": ["Biochemistry"],
    "生理学教研室": ["Physiology"],
    "病理生理学教研室": ["Pathophysiology"],
    "细胞生物学教研室": ["Cell Biology"],
    "遗传学教研室": ["Genetics"],
    "微生物学教研室": ["Microbiology"],
    "免疫学教研室": ["Immunology"],
    "寄生虫学教研室": ["Parasitology"],
    "医学信息学教研室": ["Medical Informatics", "Biomedical Informatics"],
    "医学英语教研室": ["Medical English"],
    "法医物证学教研室": ["Forensic"],
    "法医病理学教研室": ["Forensic"],
    "法医精神病学教研室": ["Forensic"],
    "护理学院": ["Nursing"],
    "生理学": ["Physiology"], "神经生物学": ["Neurobiology", "Neuroscience"],
    "遗传学": ["Genetics"], "免疫学": ["Immunology"], "生物化学与分子生物学": ["Biochemistry", "Molecular Biology"],
    "人体解剖与组织胚胎学": ["Anatomy", "Histology", "Embryology"], "病理学与病理生理学": ["Pathology", "Pathophysiology"],
    "药理学": ["Pharmacology"], "内科学": ["Internal Medicine"], "外科学": ["Surgery"],
    "妇产科学": ["Obstetrics", "Gynecology"], "儿科学": ["Pediatrics"], "神经病学": ["Neurology"],
    "影像医学与核医学": ["Radiology", "Nuclear Medicine"], "临床检验诊断学": ["Clinical Laboratory"],
    "麻醉学": ["Anesthesiology"], "眼科学": ["Ophthalmology"], "耳鼻咽喉科学": ["Otolaryngology"],
    "肿瘤学": ["Oncology"], "康复医学与理疗学": ["Rehabilitation"], "口腔医学": ["Stomatology", "Oral"],
    "公共卫生与预防医学": ["Public Health", "Preventive Medicine"], "药学": ["Pharmacy", "Pharmaceutical"],
    "护理学": ["Nursing"], "中医学": ["Traditional Chinese Medicine"], "急诊医学": ["Emergency"],
    "皮肤病与性病学": ["Dermatology"], "精神病与精神卫生学": ["Psychiatry"], "全科医学": ["General Practice"],
    # 医院专家页给的是临床科室名（不是教研室名），单列一套，避免与教研室名判成「院系冲突」
    "心内科": ["Cardiology", "Cardiovascular"],
    "心血管内科": ["Cardiology", "Cardiovascular"],
    # b11：吉黑四校附院科室名
    "针灸科": ["Acupuncture", "Acupuncture and Moxibustion"],
    "康复科": ["Rehabilitation"],
    "妇科": ["Gynecology", "Gynaecology"],
    "内科": ["Internal Medicine"],
    "儿科": ["Pediatrics"],
    "骨伤科": ["Orthopedics", "Orthopaedics", "Traumatology"],
    "呼吸与危重症医学科": ["Respiratory", "Pulmonary"],
    "呼吸内科": ["Respiratory", "Pulmonary"],
    "消化内科": ["Gastroenterology", "Digestive"],
    "肾内科": ["Nephrology", "Renal"],
    "血液内科": ["Hematology"],
    "内分泌科": ["Endocrinology"],
    "风湿免疫科": ["Rheumatology"],
    "风湿免疫-变态反应科": ["Rheumatology", "Allergy"],
    "变态反应科": ["Allergy"],
    "感染内科": ["Infectious Diseases"],
    "感染疾病科": ["Infectious Diseases"],
    "普通内科": ["General Internal Medicine", "Internal Medicine"],
    "老年医学科": ["Geriatrics", "Geriatric"],
    "神经科": ["Neurology"],
    "神经内科": ["Neurology"],
    "心理医学科": ["Psychiatry", "Psychology"],
    "皮肤科": ["Dermatology"],
    "皮肤性病科": ["Dermatology"],
    "急诊科": ["Emergency"],
    "中医科": ["Traditional Chinese Medicine", "Chinese Medicine"],
    "基本外科": ["General Surgery"],
    "骨科": ["Orthopedics", "Orthopaedics"],
    "高龄骨科中心": ["Orthopedics", "Orthopaedics"],
    "心外科": ["Cardiac Surgery", "Cardiovascular Surgery"],
    "胸外科": ["Thoracic Surgery"],
    "泌尿外科": ["Urology"],
    "神经外科": ["Neurosurgery"],
    "血管外科": ["Vascular Surgery"],
    "乳腺外科": ["Breast Surgery", "Breast"],
    "肝脏外科": ["Liver Surgery", "Hepatobiliary"],
    "麻醉科": ["Anesthesiology", "Anaesthesia"],
    "妇产科": ["Obstetrics", "Gynecology"],
    "眼科": ["Ophthalmology"],
    "耳鼻喉科": ["Otolaryngology", "Otorhinolaryngology"],
    "耳鼻咽喉-头颈外科": ["Otolaryngology", "Head and Neck"],
    "口腔科": ["Stomatology", "Oral"],
    "病理科": ["Pathology"],
    "检验科": ["Clinical Laboratory", "Laboratory Medicine"],
    "放射科": ["Radiology"],
    "放射与核医学科": ["Radiology", "Nuclear Medicine"],
    "放射治疗科": ["Radiation Oncology", "Radiotherapy"],
    "介入放射科": ["Interventional Radiology", "Interventional"],
    "核医学科": ["Nuclear Medicine"],
    "超声诊断科": ["Ultrasound"],
    "血管超声诊断科": ["Ultrasound", "Vascular"],
    "输血科": ["Blood Transfusion", "Transfusion"],
    "药剂科": ["Pharmacy"],
    "病案科": ["Medical Record"],
    "营养科": ["Nutrition"],
    "肿瘤内科": ["Medical Oncology", "Oncology"],
    "康复医学科": ["Rehabilitation"],
    "健康管理科": ["Health Management"],
    "甲状腺乳腺疾病诊疗中心": ["Thyroid", "Breast"],
    # b10：中国医大基础医学院教研室
    "病理学教研室": ["Pathology"],
    "病原生物学教研室": ["Microbiology", "Parasitology", "Pathogen"],
    "干细胞与再生医学教研室": ["Stem Cell", "Regenerative Medicine"],
    # b10：辽宁中医附院出诊表用「XX门诊」
    "儿科门诊": ["Pediatrics"],
    "妇产科门诊": ["Obstetrics", "Gynecology"],
    "脑病科门诊": ["Neurology"],
    "干诊科/老年病科门诊": ["Geriatrics"],
    "风湿科门诊": ["Rheumatology"],
    "骨一科门诊": ["Orthopedics", "Orthopaedics"],
    "骨二科门诊": ["Orthopedics", "Orthopaedics"],
    "皮肤科门诊": ["Dermatology"],
    "内分泌科门诊": ["Endocrinology"],
    "脾胃病科门诊": ["Gastroenterology"],
    "肾内科门诊": ["Nephrology"],
    "神经内科门诊": ["Neurology"],
    "肿瘤科门诊": ["Oncology"],
    "血液科门诊": ["Hematology"],
    "心内1科门诊": ["Cardiology"],
    "心内2科门诊": ["Cardiology"],
    "呼吸内科门诊": ["Respiratory", "Pulmonary"],
    # b12：中医类附院科室名（含「XX（西医名）」双写法，grade() 会先剥括号再查）
    "心血管病科": ["Cardiology", "Cardiovascular"],
    "心病科": ["Cardiology"],
    "脑病科": ["Neurology"],
    "脑病一科": ["Neurology"],
    "脾胃病科": ["Gastroenterology", "Digestive"],
    "脾胃肝胆病科": ["Gastroenterology", "Hepatology", "Digestive"],
    "肺病科": ["Respiratory", "Pulmonary"],
    "肾病科": ["Nephrology", "Renal"],
    "肝病科": ["Hepatology", "Liver"],
    "血液病科": ["Hematology"],
    "风湿病科": ["Rheumatology"],
    "老年病科": ["Geriatrics", "Geriatric"],
    "针灸科": ["Acupuncture", "Acupuncture and Moxibustion"],
    "推拿科": ["Tuina", "Massage", "Manipulation"],
    "针灸推拿康复中心": ["Acupuncture", "Tuina", "Rehabilitation"],
    "针灸康复中心": ["Acupuncture", "Rehabilitation"],
    "康复二科": ["Rehabilitation"],
    "治未病中心": ["Preventive", "Preventive Treatment"],
    "肿瘤医学中心": ["Oncology", "Tumor"],
    "骨伤医学中心": ["Orthopedics", "Orthopaedics", "Traumatology"],
    "妇产医学中心": ["Obstetrics", "Gynecology"],
    "儿童医学中心": ["Pediatrics", "Children"],
    "生殖与遗传科": ["Reproductive", "Genetics"],
    "周围血管病科": ["Vascular"],
    "肛肠科": ["Anorectal", "Colorectal", "Proctology"],
    "重症医学科": ["Intensive Care", "Critical Care"],
    "疼痛科": ["Pain"],
    "感染科": ["Infectious Diseases"],
    "药学部": ["Pharmacy", "Pharmaceutical"],
    "超声影像科": ["Ultrasound", "Imaging"],
    "中医内科": ["Traditional Chinese Medicine", "Internal Medicine"],
    "中医外科": ["Traditional Chinese Medicine", "Surgery"],
    "中医妇科": ["Traditional Chinese Medicine", "Gynecology"],
    "中医儿科": ["Traditional Chinese Medicine", "Pediatrics"],
    "中医骨伤科": ["Traditional Chinese Medicine", "Orthopedics", "Traumatology"],
    "中西医结合内科": ["Integrative Medicine", "Internal Medicine"],
    "中西医结合妇产科": ["Integrative Medicine", "Obstetrics", "Gynecology"],
    # b13 常见科室
    "呼吸与危重症医学科": ["Respiratory", "Pulmonary", "Critical Care"],
    "风湿免疫科": ["Rheumatology", "Immunology"],
    "老年医学科": ["Geriatrics", "Geriatric"],
    "感染性疾病科": ["Infectious Diseases"],
    "全科医学科": ["General Practice", "Family Medicine"],
    "胃肠外科": ["Gastrointestinal Surgery", "Gastrointestinal"],
    "关节外科": ["Joint Surgery", "Orthopedics"],
    "脊柱外科": ["Spine Surgery", "Spine"],
    "创伤外科": ["Trauma"],
    "神经外科": ["Neurosurgery"],
    "胸外科": ["Thoracic Surgery"],
    "血管外科": ["Vascular Surgery"],
    "肝胆外科": ["Hepatobiliary Surgery", "Hepatobiliary"],
    "心脏大血管外科": ["Cardiac Surgery", "Cardiovascular Surgery"],
    "产科": ["Obstetrics"],
    "生殖医学科": ["Reproductive Medicine", "Reproductive"],
    "儿外科": ["Pediatric Surgery"],
    "放射科": ["Radiology"],
    "超声医学科": ["Ultrasound"],
    "核医学科": ["Nuclear Medicine"],
    "检验科": ["Clinical Laboratory", "Laboratory Medicine"],
    "病理科": ["Pathology"],
    "输血科": ["Blood Transfusion", "Transfusion"],
    "临床营养科": ["Clinical Nutrition", "Nutrition"],
    "口腔医学中心": ["Stomatology", "Oral"],
    "脑病科": ["Neurology", "Encephalopathy"],
    "脾胃病科": ["Gastroenterology", "Spleen and Stomach"],
    "呼吸病科(PCCM)": ["Respiratory", "Pulmonary"],
    "肿瘤科": ["Oncology", "Tumor"],
    "乳腺科": ["Breast"],
    "皮肤科": ["Dermatology"],
    "耳鼻喉科": ["Otolaryngology", "Otorhinolaryngology"],
    "心血管科": ["Cardiology", "Cardiovascular"],
    "针灸科": ["Acupuncture"],
    "康复科": ["Rehabilitation"],
    "骨伤科": ["Orthopedics", "Traumatology"],
    "普外科": ["General Surgery"],
    "肛肠科": ["Anorectal", "Proctology"],
    "推拿科": ["Tuina", "Massage"],
    "治未病科": ["Preventive Treatment", "Preventive Medicine"],
    "针刀科": ["Acupotomy"],
    "肠癌专病门诊": ["Colorectal"],
}


def sess():
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    return s


def esearch(s, term, retmax=10):
    for _ in range(3):
        try:
            r = s.get(f"{EUTILS}/esearch.fcgi", params={
                "db": "pubmed", "term": term, "retmax": retmax,
                "retmode": "json", "sort": "relevance"}, timeout=30)
            if r.status_code == 200:
                return r.json()["esearchresult"].get("idlist", [])
        except Exception:
            pass
        time.sleep(1.5)
    return []


def efetch(s, pmids):
    if not pmids:
        return None
    for _ in range(3):
        try:
            r = s.get(f"{EUTILS}/efetch.fcgi", params={
                "db": "pubmed", "id": ",".join(pmids), "retmode": "xml"}, timeout=60)
            if r.status_code == 200:
                return ET.fromstring(r.content)
        except Exception:
            pass
        time.sleep(1.5)
    return None


def authors(root):
    out = []
    if root is None:
        return out
    for art in root.iter("PubmedArticle"):
        pmid = art.findtext(".//PMID") or ""
        title = art.findtext(".//ArticleTitle") or ""
        for a in art.iter("Author"):
            out.append({
                "pmid": pmid, "title": title[:120],
                "last": a.findtext("LastName") or "",
                "fore": a.findtext("ForeName") or "",
                "initials": a.findtext("Initials") or "",
                "affs": [x.findtext("Affiliation") or "" for x in a.iter("AffiliationInfo")],
            })
    return out


SURNAME_FIX = {"曾": "Zeng", "单": "Shan", "解": "Xie", "查": "Zha", "仇": "Qiu", "区": "Ou",
               "朴": "Piao", "乐": "Yue", "覃": "Qin", "盖": "Ge", "缪": "Miao", "繁": "Po",
               "员": "Yun", "冒": "Mo", "折": "She", "尉": "Yu", "重": "Chong", "牟": "Mou"}


def parts(name):
    """返回 (姓, 名拼音列表)；姓氏按常见多音字表纠正（曾 Zeng 而非 Ceng）。"""
    py = lazy_pinyin(name)
    if not py:
        return "", []
    sur = SURNAME_FIX.get(name[0], py[0].capitalize())
    given = [p.capitalize() for p in py[1:]]
    return sur, given


def variants(name):
    sur, given = parts(name)
    if not given:
        return []
    concat = given[0] + "".join(g.lower() for g in given[1:])
    space = " ".join(given)
    ini = "".join(g[0].upper() for g in given)
    blank = "".join(given)
    vs = [{"q": f"{sur} {concat}", "kind": "full_concat", "ambiguous": False},
          {"q": f"{sur} {space}", "kind": "full_space", "ambiguous": False},
          {"q": f"{sur} {blank}", "kind": "full_nospace", "ambiguous": False}]
    # ü 的两种英文写法（吕：Lv / Lu），只做 v→u，避免 Lu→Lv 造成额外误配
    if "v" in f"{sur}{concat}".lower():
        vs.append({"q": f'{sur} {concat.replace("v", "u")}',
                   "kind": "full_v2u", "ambiguous": False})
    # 复名连字符写法（Kewu → Ke-Wu）
    if len(given) >= 2:
        vs.append({"q": f"{sur} {'-'.join(given)}", "kind": "full_hyphen", "ambiguous": False})
    if len(ini) == 1:
        vs.append({"q": f"{sur} {ini}", "kind": "initial_1", "ambiguous": True})
    else:
        vs.append({"q": f"{sur} {ini}", "kind": "initial_2", "ambiguous": False})
    return vs


def name_ok(a, sur, concat, space, ini):
    if a["last"].lower() != sur.lower():
        return False
    fore = (a["fore"] or "").strip()
    if len(fore) >= 3:  # 完整名，精确比对全拼
        f = re.sub(r"[^a-z]", "", fore.lower())
        return f == re.sub(r"[^a-z]", "", concat.lower()) or f == re.sub(r"[^a-z]", "", space.lower())
    fi = (a["initials"] or fore).upper().replace(" ", "")
    return fi == ini.upper()


def dept_tokens(dept):
    """科室英文关键词：先查全名，再剥掉「（西医名）」括号后查一次。"""
    if not dept:
        return []
    toks = DEPT_TOKENS.get(dept)
    if toks:
        return toks
    base = re.split(r"[（(]", dept)[0].strip()
    return DEPT_TOKENS.get(base, [])


def dept_of(text):
    hits = []
    low = text.lower()
    for dept, toks in DEPT_TOKENS.items():
        for t in toks:
            if t.lower() in low:
                hits.append(dept)
                break
    return hits


def strip_org(text, school):
    """去掉校名/院名英文串，避免「Traditional Chinese Medicine」这类院名被当成科室词。"""
    t = text
    for tok in school["unit_tokens"]:
        t = re.sub(re.escape(tok), " ", t, flags=re.I)
    return t


def grade(p, a, kind, ambiguous_var, school):
    """返回 (confidence, reason)。主要单位优先：只看第一 aff 与前两条 aff。"""
    affs = [x for x in a["affs"] if x.strip()]
    if not affs:
        return None, "无作者级单位"
    prim = affs[0]
    cand = affs[:2]
    prim_dept = strip_org(prim, school)
    unit_hit_prim = any(t.lower() in prim.lower() for t in school["unit_tokens"])
    unit_hit_cand = any(t.lower() in " ".join(cand).lower() for t in school["unit_tokens"])
    mine = dept_tokens(p.get("department") or "")
    dept_hit = any(t.lower() in " ".join(cand).lower() for t in mine)
    others = []
    mine_low = [t.lower() for t in mine]
    # 只有本人科室能映射到英文关键词时才谈「院系冲突」；科室未映射就无法断言冲突，
    # 否则像「心脏内科」这种没进词表的科室，会把心外科论文一律判成跨院。
    if mine:
        for dept, toks in DEPT_TOKENS.items():
            if dept == p.get("department"):
                continue
            # 与本人科室同词的关键词（如「妇产科」与「妇产科学」）不算冲突；
            # 比对前先剥掉校名/院名，避免「Traditional Chinese Medicine」这类院名被当成科室
            if any(t.lower() in prim_dept.lower() and t.lower() not in mine_low for t in toks):
                others.append(dept)
    if ambiguous_var:
        return "ambiguous", "单字母缩写变体"
    if p.get("name_dup"):
        return "ambiguous", "同校同名"
    # 主要单位为外校/外院：直接排除，不做同校推断
    if not unit_hit_prim:
        if unit_hit_cand:
            return "ambiguous", "secondary_aff_hit：仅第二单位命中本校"
        return None, "主要单位为外校/外院，排除"
    if others and not dept_hit:
        return "ambiguous", "院系冲突：" + "/".join(others[:2])
    if kind.startswith("full") and dept_hit:
        return "high", "全拼+主要单位院系命中"
    if kind.startswith("full"):
        return "medium", "全拼+主要单位学院命中（科室未命中）"
    return "low", "缩写+主要单位命中"


def pick_aff(affs, dept, unit_token):
    """优先返回含科室/院系词的那条 aff，方便复核直接看到科室对应关系。"""
    mine = dept_tokens(dept or "")
    for x in affs:
        if any(k.lower() in x.lower() for k in mine):
            return x
    for x in affs:
        if unit_token.lower() in x.lower():
            return x
    return affs[0] if affs else ""


def sample_people(rows, n):
    buckets = {}
    for r in rows:
        buckets.setdefault((r.get("unit",""), r.get("department","")), []).append(r)
    rnd = random.Random(SEED)
    for k in buckets:
        rnd.shuffle(buckets[k])
    keys = sorted(buckets)
    picked, i = [], 0
    while len(picked) < n and any(buckets[k] for k in keys):
        k = keys[i % len(keys)]
        if buckets[k]:
            picked.append(buckets[k].pop())
        i += 1
    return picked


def main():
    key = sys.argv[1] if len(sys.argv) > 1 else "北医"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 50
    shard = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    shards = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    inst = {"北医": "北京大学医学部", "中山医": "中山大学中山医学院",
            "河北医科": "河北医科大学"}.get(key, key)
    rows = []
    for fn in sorted(os.listdir(os.path.join(ROOT, "roster"))):
        if fn.endswith(".jsonl"):
            rows += [json.loads(l) for l in open(os.path.join(ROOT, "roster", fn), encoding="utf-8")
                     if l.strip()]
    rows = [r for r in rows if r["institution"] == inst]
    dup = {}
    for r in rows:
        dup[r["name"]] = dup.get(r["name"], 0) + 1
    people = sample_people(rows, n)
    if shards > 1:
        people = [p for i, p in enumerate(people) if i % shards == shard]
    os.makedirs(os.path.join(ROOT, "metadata"), exist_ok=True)
    # 分片并行时用 CALIB_SUFFIX 写各自文件（如 _s0），跑完再合并，避免并发追加互相截断
    out = os.path.join(ROOT, "metadata",
                       f"calibration_v2_{key}{os.environ.get('CALIB_SUFFIX', '')}.jsonl")
    done = set()
    if os.path.exists(out):
        for line in open(out, encoding="utf-8"):
            if line.strip():
                done.add(json.loads(line)["name"])
    s = sess()
    school = SCHOOL[inst]
    fh = open(out, "a", encoding="utf-8")
    for p in people:
        if p["name"] in done:
            continue
        sur, given = parts(p["name"])
        concat = given[0] + "".join(x.lower() for x in given[1:]) if given else ""
        space = " ".join(given)
        ini = "".join(x[0].upper() for x in given)
        rec = {"name": p["name"], "institution": inst, "unit": p["unit"],
               "department": p.get("department", ""), "title": p.get("title", ""),
               "name_dup": dup.get(p["name"], 0) > 1,
               "tries": [], "confidence": None, "reason": "", "evidence": [],
               "usable": False, "status": "not_found"}
        best = None
        for v in variants(p["name"]):
            if v.get("ambiguous"):
                rec["tries"].append({"q": v["q"], "kind": v["kind"], "aff": "",
                                     "pmids": 0, "graded": 0})
                continue
            # 检索只用宽单位串；院系层级由作者本人 affiliation 在 grade() 里核对
            for t in school["broad"]:
                term = f'"{v["q"]}"[Author] AND "{t}"[Affiliation]'
                pmids = esearch(s, term)
                time.sleep(0.9)
                if not pmids:
                    rec["tries"].append({"q": v["q"], "kind": v["kind"], "aff": t, "pmids": 0})
                    continue
                root = efetch(s, pmids[:10])
                time.sleep(0.9)
                confs = []
                for a in authors(root):
                    if not name_ok(a, sur, concat, space, ini):
                        continue
                    c, why = grade(p, a, v["kind"], v.get("ambiguous"), school)
                    if not c:
                        continue
                    confs.append({"pmid": a["pmid"], "author": f'{a["last"]} {a["fore"] or a["initials"]}',
                                  "aff": pick_aff(a["affs"], p.get("department"), t)[:200],
                                  "title": a["title"], "confidence": c, "reason": why})
                rec["tries"].append({"q": v["q"], "kind": v["kind"], "aff": t,
                                     "pmids": len(pmids), "graded": len(confs)})
                if confs:
                    rank = {"high": 3, "medium": 2, "low": 1, "ambiguous": 0}
                    top = max(confs, key=lambda x: rank[x["confidence"]])
                    if not best or rank[top["confidence"]] > rank[best["confidence"]]:
                        best = top
                        rec["evidence"] = confs[:3]
                if best and best["confidence"] == "high":
                    break
            if best and best["confidence"] == "high":
                break
        if best:
            rec["confidence"] = best["confidence"]
            rec["reason"] = best["reason"]
            rec["usable"] = best["confidence"] in ("high", "medium")
            rec["status"] = ("confirmed" if rec["usable"] else
                             "ambiguous" if best["confidence"] == "ambiguous" else "low_only")
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        fh.flush()
        print(f'{p["name"]:4} {rec["status"]:10} {rec["confidence"] or "-":9} '
              f'{[t["q"] for t in rec["tries"]][:3]}')
    fh.close()


if __name__ == "__main__":
    main()
