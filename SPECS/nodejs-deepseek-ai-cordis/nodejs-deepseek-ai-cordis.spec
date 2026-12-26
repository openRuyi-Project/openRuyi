# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-cordis
Version:        4.2.1
Release:        %autorelease
Summary:        Meta-Framework for Modern JavaScript Applications
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:c5e5621866ea523312886dbbc6973f4f21d6a24b5a86d294ec936ca20c802489
Source0:        https://registry.npmjs.org/@deepseek-ai/cordis/-/cordis-4.2.1.tgz
Provides:       npm(@deepseek-ai/cordis) = 4.2.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@standard-schema/spec) = 1.1.0
BuildRequires:  npm(@deepseek-ai/cosmokit) = 1.10.1
Requires:       npm(@standard-schema/spec) = 1.1.0
Requires:       npm(@deepseek-ai/cosmokit) = 1.10.1

%description
Meta-Framework for Modern JavaScript Applications

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cordis/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cordis/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/cordis

%changelog
%autochangelog
