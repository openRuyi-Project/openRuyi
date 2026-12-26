# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-app-boot
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Shared boot glue for the app bins: .env loading, fail-loud Loader guards, snapshot-aware config resolution, and the Loader boot sequence
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:5713d83ee9a9d5c7ac16d2d459ce43f639557f82f967d4dddfdf8ddf8e3023bc
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-app-boot/-/dsh-app-boot-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-package-manifest) = 0.3.0-rc.5
BuildRequires:  npm(@eslint-community/regexpp) = 4.12.4
BuildRequires:  npm(yaml) = 2.9.1
BuildRequires:  npm(ajv) = 8.20.0
BuildRequires:  npm(node-addon-require-builtin) = 0.1.10
BuildRequires:  npm(resolve.exports) = 2.0.4
BuildRequires:  npm(semver) = 7.8.6
BuildRequires:  npm(@deepseek-ai/dsh-native-command) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis-plugin-group) = 1.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-include) = 1.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-atomic-write) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-package-manifest) = 0.3.0-rc.5
Requires:       npm(@eslint-community/regexpp) = 4.12.4
Requires:       npm(yaml) = 2.9.1
Requires:       npm(ajv) = 8.20.0
Requires:       npm(node-addon-require-builtin) = 0.1.10
Requires:       npm(resolve.exports) = 2.0.4
Requires:       npm(semver) = 7.8.6
Requires:       npm(@deepseek-ai/dsh-native-command) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis-plugin-group) = 1.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-include) = 1.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Shared boot glue for the app bins: .env loading, fail-loud Loader guards, snapshot-aware config resolution, and the Loader boot sequence

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-app-boot/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-app-boot/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-app-boot

%changelog
%autochangelog
