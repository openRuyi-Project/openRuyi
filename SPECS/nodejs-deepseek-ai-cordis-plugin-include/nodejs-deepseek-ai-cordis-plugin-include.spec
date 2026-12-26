# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-cordis-plugin-include
Version:        1.2.1
Release:        %autorelease
Summary:        Include files in cordis configurations
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:7213c0961ae63b873f49cbd8fb687ba46b63bb55be0fa5f0cae79a4ea732aa1e
Source0:        https://registry.npmjs.org/@deepseek-ai/cordis-plugin-include/-/cordis-plugin-include-1.2.1.tgz
Provides:       npm(@deepseek-ai/cordis-plugin-include) = 1.2.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cosmokit) = 1.10.1
BuildRequires:  npm(yaml) = 2.9.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cosmokit) = 1.10.1
Requires:       npm(yaml) = 2.9.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Include files in cordis configurations

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-include/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-include/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-include

%changelog
%autochangelog
