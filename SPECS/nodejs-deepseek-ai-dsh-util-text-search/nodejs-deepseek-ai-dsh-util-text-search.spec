# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-util-text-search
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Multilingual fuzzy filtering for in-memory search lists
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:a07cf24a6e2e03461237b9996274b4a830ecc10022bae05133ffd9f59513c31f
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-util-text-search/-/dsh-util-text-search-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-util-text-search) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-package-manifest) = 0.3.0-rc.5
BuildRequires:  npm(fuzzysort) = 4.0.2
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-package-manifest) = 0.3.0-rc.5
Requires:       npm(fuzzysort) = 4.0.2
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Multilingual fuzzy filtering for in-memory search lists

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-text-search/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-text-search/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-text-search

%changelog
%autochangelog
